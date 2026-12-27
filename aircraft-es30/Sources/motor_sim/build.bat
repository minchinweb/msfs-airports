@echo off
rem Compiles motor_sim.cpp into the preset's wasm folder, with the SDK's own compiler.
rem Visual Studio is not needed. Build the ES-30 package afterwards.
setlocal
set "SDK=C:\MSFS 2024 SDK"
if exist "%MSFS2024_SDK%\WASM\llvm\bin\clang-cl.exe" set "SDK=%MSFS2024_SDK%"
set "W=%SDK%\WASM"
set "LIB_WASI=%W%\wasi-sysroot\lib\wasm32-wasi"
set "OUT=%~dp0..\..\PackageSources\SimObjects\Airplanes\cardboardgt-aircraft-es30-fse\presets\cardboardgt\es30_fse_dh8a\wasm"
set "OBJ=%TEMP%\es30_fse_motor_sim.o"
if not exist "%OUT%" mkdir "%OUT%"

"%W%\llvm\bin\clang-cl.exe" --driver-mode=g++ --target=wasm32-unknown-wasi --sysroot="%W%\wasi-sysroot" ^
  -D_MSFS_WASM=1 -D__wasi__ -D_LIBCPP_HAS_NO_THREADS -mthread-model single -fno-exceptions -fms-extensions ^
  -fvisibility=hidden -ffunction-sections -fdata-sections -std=c++17 -O3 -Wall -Wno-unused-parameter ^
  -I "%W%\include" -c "%~dp0motor_sim.cpp" -o "%OBJ%" || exit /b 1

"%W%\llvm\bin\wasm-ld.exe" --no-entry --allow-undefined --export-dynamic --export-table --gc-sections --strip-debug ^
  --export=__wasm_call_ctors --export=malloc --export=free --export=mallinfo ^
  --export=mchunkit_begin --export=mchunkit_next --export=get_pages_state --export=mark_decommit_pages ^
  --export=GetSimConnectVersion --export=GetExtensionVersion --export=GetExtensionVersionBuffer ^
  "%OBJ%" --whole-archive "%W%\WasmVersions\MSFS_WasmVersions.a" --no-whole-archive ^
  -L "%LIB_WASI%" -lc "%LIB_WASI%\libclang_rt.builtins-wasm32.a" ^
  -o "%OUT%\es30_fse_motor_sim.wasm" || exit /b 1
del "%OBJ%"
echo Built "%OUT%\es30_fse_motor_sim.wasm"
