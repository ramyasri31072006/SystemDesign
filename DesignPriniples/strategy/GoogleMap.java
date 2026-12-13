
public class GoogleMap {
    // Class implementation goes here

    private PathCalculator pathCalculator;
   public GoogleMap(String mode){
    this.pathCalculator = new WalkPathCalculator();
   }

   public Path calculatePath(String startLocation, String endLocation) {
        // Use the pathCalculator to calculate the path
        return pathCalculator.calculate(startLocation, endLocation);
    }

}