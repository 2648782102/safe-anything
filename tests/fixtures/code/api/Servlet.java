float rand = new java.util.Random().nextFloat();
String rememberMeKey = Float.toString(rand).substring(2);
double value = Math.random();
String sessionId = Double.toString(value);
byte[] bytes = new byte[16]; new java.security.SecureRandom().nextBytes(bytes);
String tokenFromSecure = Base64.getEncoder().encodeToString(bytes);
int jitter = new Random().nextInt(100);
Thread.sleep(jitter);
