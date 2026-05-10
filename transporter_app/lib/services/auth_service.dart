import 'package:shared_preferences/shared_preferences.dart';

class AuthService {
  static const String accessTokenKey = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc4NDEzMzkwLCJpYXQiOjE3Nzg0MTMwOTAsImp0aSI6IjA3ZTZjZTQ5MTBjYzRlNGNiMjkxNTU4NTdkOTM0ZGQ1IiwidXNlcl9pZCI6IjEifQ.6g5xOlanjHcyXSl_Oj7GMrEkn2aoE0oSi8U_pf5KO6s";
  static const String refreshTokenKey = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3ODQ5OTQ5MCwiaWF0IjoxNzc4NDEzMDkwLCJqdGkiOiJiN2E5MDI3YzljYzU0NWQ5YTEzZTMyNTkwMDZhMjkxOSIsInVzZXJfaWQiOiIxIn0.LEySmpYTUwKxe73qD6GM0JLci-FX60jAfJg2Gghbe-o";

  // SAVE TOKENS
  Future<void> saveTokens(String access, String refresh) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(accessTokenKey, access);
    await prefs.setString(refreshTokenKey, refresh);
  }

  // GET ACCESS TOKEN
  Future<String?> getAccessToken() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(accessTokenKey);
  }

  // CLEAR TOKENS (LOGOUT)
  Future<void> clearTokens() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(accessTokenKey);
    await prefs.remove(refreshTokenKey);
  }
}