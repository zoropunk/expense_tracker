import 'dart:convert';
import 'package:http/http.dart' as http;

class TripService {
  static Future<void> fetchTrips() async {
    final response = await http.get(
      Uri.parse("http://127.0.0.1:8000/api/trips/"),
    );

    if (response.statusCode == 200) {
      print("Trips loaded");
      print(response.body);
    } else {
      print("Error: ${response.statusCode}");
    }
  }
}