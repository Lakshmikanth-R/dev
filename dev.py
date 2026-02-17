import 'package:flutter/material.dart';

void main()=>runApp(MaterialApp(home:Login()));

class Login extends StatelessWidget{
  Widget build(c)=>Scaffold(body:Center(child:Column(
      mainAxisSize:MainAxisSize.min,children:[
    Image.network(
        'data:image/jpeg;base64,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',
        loadingBuilder: (context, child, loadingProgress) {
          if (loadingProgress == null) return child;
          return const CircularProgressIndicator();
        },
        errorBuilder: (context, error, stackTrace) {
          return const Text('Failed to load image');
        }),
    TextField(decoration:InputDecoration(hintText:'Username',border: OutlineInputBorder())),
    TextField(obscureText:true,decoration:InputDecoration(hintText:'Password',border: OutlineInputBorder())),
    ElevatedButton(child:Text('Login'),
        onPressed:()=>Navigator.push(c,MaterialPageRoute(builder:(_)=>Home())))
  ])));
}

class Home extends StatelessWidget{
  Widget build(c)=>Scaffold(
    appBar:AppBar(title:Text('Phone store')),
    drawer:Drawer(child:ListView(children:[
      DrawerHeader(child:Text('Menu',style:TextStyle(fontSize:22,fontWeight:FontWeight.bold)),),
      ListTile(title:Text('Phones'),
          onTap:()=>Navigator.push(c,MaterialPageRoute(builder:(_)=>PhoneList()))),

      ListTile(title:Text('My Orders'),
          onTap:()=>Navigator.push(c,MaterialPageRoute(builder:(_)=>  Orders()))),
      ListTile(title:Text('Logout'),
          onTap:()=>Navigator.push(c,MaterialPageRoute(builder:(_)=>Login()))),
    ])),
    body:Center(child:Text('Welcome 📱')),
  );
}

class PhoneList extends StatelessWidget {
  final List<String> phones = [
    'Realme p3',
    'Moto g64',
    'iPhone 15',
    'Samsung Galaxy S23',
    
    
  ];

  @override
  Widget build(BuildContext c) => Scaffold(
        appBar: AppBar(title: Text('Available Phones')),
        body: ListView.builder(
          itemCount: phones.length,
          itemBuilder: (context, i) => ListTile(
            leading: Icon(Icons.phone_android),
            title: Text(phones[i]),
            trailing: ElevatedButton(
              child: Text('Order'),
              onPressed: () => Navigator.push(
                  c,
                  MaterialPageRoute(
                      builder: (_) =>
                          OrderDetails(phoneName: phones[i]))),
            ),
          ),
        ),
      );
}

class OrderDetails extends StatelessWidget {
  final String phoneName;

  OrderDetails({required this.phoneName});

  @override
  Widget build(BuildContext c) => Scaffold(
        appBar: AppBar(title: Text('Order Details')),
        body: Center(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text('Phone: $phoneName',
                  style: TextStyle(fontSize: 18)),
              SizedBox(height: 10),
              Text('Status: Order Placed Successfully ✅'),
              SizedBox(height: 20),
              ElevatedButton(
                  child: Text('Back to Home'),
                  onPressed: () => Navigator.pop(c)),
            ],
          ),
        ),
      );
}

class Orders extends StatelessWidget {
  @override
  Widget build(BuildContext c) => Scaffold(
        appBar: AppBar(title: Text('My Orders')),
        body: Center(
          child: Text(
            'Your orders will appear here 📦'
          ),
        ),
      );
}