import 'package:flutter/material.dart';
import 'api_service.dart';
import 'services/trip_service.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Dashboard(),
    );
  }
}


class Dashboard extends StatefulWidget {
  const Dashboard({super.key});

  @override
  State<Dashboard> createState() => _DashboardState();
}

class _DashboardState extends State<Dashboard> {
  late Future<List<dynamic>> trips;

  @override
  void initState() {
    super.initState();
    trips = ApiService.getTrips();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Trips")),
      body: FutureBuilder<List<dynamic>>(
        future: trips,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }

          if (snapshot.hasError) {
            return Center(child: Text("Error: ${snapshot.error}"));
          }

          final data = snapshot.data ?? [];

          return ListView.builder(
            itemCount: data.length,
            itemBuilder: (context, index) {
              final trip = data[index];

              return Card(
                child: ListTile(
                  title: Text(trip["truck_no"]),
                  subtitle: Text(
                    "${trip["source"]} → ${trip["destination"]}",
                  ),
                  trailing: Text("₹${trip["income"]}"),
                ),
              );
            },
          );
        },
      ),
    );
  }
}

TripService.fetchTrips();