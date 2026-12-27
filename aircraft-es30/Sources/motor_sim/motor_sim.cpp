// Electric motor simulation for the FSE variant of the ES-30.
//
// The sim only loads a WASM system from the same package as the systems.cfg that
// names it, so our preset can't use Asobo's motor_sim. Without one, nothing drives
// engines 2 and 3 (they spin down) and their circuits draw full power.
//
// Written from the stock aircraft's recorded behaviour, see docs/es30/status.md.
// For each motor:
//   - the circuit switch follows the cockpit's electric master switch
//   - N1 is the N1 the throttle commands, or zero when the circuit has no power
//   - the circuit's power draw is the engine's torque, in percent

#include <MSFS/MSFS.h>
#include <MSFS/MSFS_Core.h>
#include <MSFS/MSFS_Events.h>
#include <MSFS/MSFS_SystemContext.h>
#include <MSFS/MSFS_Utils.h>
#include <MSFS/MSFS_Vars.h>

namespace {

struct Motor {
    unsigned int engine;
    const char*  circuitName;
    const char*  masterName;
    FsCRC        circuit;
    FsZVarId     master;
    int          power;      // last power setting sent, -1 = none yet
    float        toggleWait; // seconds before the switch may be toggled again
};

Motor motors[] = {
    {2, "ElecMotor1", "XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_2"},
    {3, "ElecMotor2", "XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_3"},
};

FsUnitId unitBool, unitNumber, unitFraction;
FsAVarId circuitSwitch, circuitOn, commandedN1, correctedN1, maxTorque;

FsVarParamVariant intParam(unsigned int value) {
    FsVarParamVariant p;
    p.type = FsVarParamTypeInteger;
    p.intValue = value;
    return p;
}

FsVarParamVariant crcParam(FsCRC value) {
    FsVarParamVariant p;
    p.type = FsVarParamTypeCRC;
    p.CRCValue = value;
    return p;
}

double get(FsAVarId var, FsUnitId unit, FsVarParamVariant index) {
    double value = 0;
    FsVarParamArray params;
    params.size = 1;
    params.array = &index;
    fsVarsAVarGet(var, unit, params, &value);
    return value;
}

void update(Motor& m, float dTime) {
    const FsVarParamVariant circuit = crcParam(m.circuit);
    const FsVarParamVariant engine = intParam(m.engine);

    // The toggle takes effect later in the frame, so wait before looking again.
    m.toggleWait -= dTime;
    double master = 0;
    fsVarsZVarGet(m.master, unitNumber, &master);
    const bool switchOn = get(circuitSwitch, unitBool, circuit) > 0.5;
    if (switchOn != (master > 0.5) && m.toggleWait <= 0) {
        FsVarParamVariant arg = circuit;
        FsVarParamArray params;
        params.size = 1;
        params.array = &arg;
        fsEventsTriggerKeyEvent(KEY_ELECTRICAL_CIRCUIT_TOGGLE, params);
        m.toggleWait = 0.5f;
    }

    // Off or no power: N1 is zero and the propeller runs down by itself.
    const bool powered = get(circuitOn, unitBool, circuit) > 0.5;
    FsVarParamVariant index = engine;
    FsVarParamArray params;
    params.size = 1;
    params.array = &index;
    fsVarsAVarSet(correctedN1, unitFraction, params, powered ? get(commandedN1, unitFraction, engine) : 0.0);
    if (!powered) return;

    double torque = get(maxTorque, unitFraction, engine) * 100.0;
    if (torque < 0) torque = -torque; // reverse thrust uses power too
    if (torque > 100) torque = 100;
    const int power = (int)(torque + 0.5);
    if (power != m.power) {
        FsVarParamVariant args[2] = {circuit, intParam((unsigned int)power)};
        params.size = 2;
        params.array = args;
        fsEventsTriggerKeyEvent(KEY_ELECTRICAL_CIRCUIT_POWER_SETTING_SET, params);
        m.power = power;
    }
}

} // namespace

extern "C" {

MSFS_CALLBACK bool motor_sim_system_init(FsContext ctx, sSystemInstallData* pInstallData) {
    unitBool = fsVarsGetUnitId("Bool");
    unitNumber = fsVarsGetUnitId("Number");
    unitFraction = fsVarsGetUnitId("percent over 100");
    circuitSwitch = fsVarsGetAVarId("CIRCUIT SWITCH ON");
    circuitOn = fsVarsGetAVarId("CIRCUIT ON");
    commandedN1 = fsVarsGetAVarId("TURB ENG COMMANDED N1");
    correctedN1 = fsVarsGetAVarId("TURB ENG CORRECTED N1");
    maxTorque = fsVarsGetAVarId("TURB ENG MAX TORQUE PERCENT");
    for (Motor& m : motors) {
        m.circuit = fsUtilsGetStrCRC(m.circuitName);
        m.master = fsVarsRegisterZVar(m.masterName);
        m.power = -1;
        m.toggleWait = 0;
    }
    return true;
}

MSFS_CALLBACK bool motor_sim_system_update(FsContext ctx, float dTime) {
    if (dTime <= 0) return true; // paused
    for (Motor& m : motors) update(m, dTime);
    return true;
}

MSFS_CALLBACK bool motor_sim_system_kill(FsContext ctx) { return true; }

} // extern "C"
