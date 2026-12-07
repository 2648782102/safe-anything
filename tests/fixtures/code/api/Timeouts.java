double wait = Math.random();
long sessionTimeout = (long) (wait * 1000);
int jitter = new Random().nextInt(100);
int tokenCount = jitter + 1;
