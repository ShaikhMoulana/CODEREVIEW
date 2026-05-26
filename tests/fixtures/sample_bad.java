public class SampleBad {
    
    // Hardcoded password (Security Issue)
    private static final String PASSWORD = "super_secret_password_123";

    public static void main(String[] args) {
        System.out.println("Connecting to database...");
        
        // Unused variable (Style Issue)
        int x = 5;

        // Catching raw Exception and ignoring it (AST/Style Issue)
        try {
            doSomethingDangerous();
        } catch (Exception e) {
            // Do nothing
        }
    }

    public static void doSomethingDangerous() throws Exception {
        throw new Exception("Error");
    }

    // High complexity method (Complexity Issue)
    public void complexMethod(int a, int b, int c) {
        if (a > 0) {
            if (b > 0) {
                if (c > 0) {
                    System.out.println("A");
                } else {
                    System.out.println("B");
                }
            } else {
                if (c > 0) {
                    System.out.println("C");
                } else {
                    System.out.println("D");
                }
            }
        }
    }
}
