
# Batch II release-candidate VM evidence

Compiler: 
blood 0.0.28 (#905363dd, store vintage #b6a0044a)
Host: Windows x86_64, Blood VM.
The exact candidate source includes all 20 Batch II development scopes, the separate consumer and eight audit tests. The native-only MemFs test is excluded from the VM; it must run on native CI. GUI source is not part of the default workspace.
~~~text
ok: check
check_exit=0
ok listed=0 picked=337 executed=337 passed=337 failed=0 skipped=0 refused=0
test_exit=0
~~~

Individual version checkpoint regressions were recorded through v0.33 (302/302); the remaining sequential archival regressions are still running independently. Their absence does not erase the full 337/337 candidate run. All staged module focused tests and eight audit tests passed separately. 77 benchmark workloads are defined; Batch II native performance results and platform/GUI checks are not measured. No stable release claim or tag.

