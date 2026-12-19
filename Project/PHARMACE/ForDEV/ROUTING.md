# Understanding Routing in Flutter

This document explains the concept of "Routing" in app development and specifically how it functions within the Pharmace app.

## What is Routing?
In software development, **Routing** is the mechanism that controls how a user navigates between different screens (or "pages") within an application. 

Think of routing as the traffic controller or GPS of your app. When a user taps a button, clicks a link, or finishes a quiz, the router determines which screen should be shown next and how the app transitions to it.

## What is its Function?
The core functions of a routing system are:
1. **Navigation:** Moving the user from Point A (e.g., Dashboard) to Point B (e.g., Note Reading Screen).
2. **State Preservation:** Remembering the history of screens the user visited so that pressing the "Back" button works correctly (managing the "Navigation Stack").
3. **Data Passing:** Passing specific information from one screen to another. For example, when tapping a specific note title from an index, the router passes the `note_id` to the Reading Screen so it knows which note to load from the database.
4. **Deep Linking:** Handling external links. If a user clicks a link to the app from an email or a website, the router interprets the link and opens the app directly to a specific internal screen.

## What can be done with Routing?
With a robust routing package (like `go_router` in Flutter), developers can achieve complex navigational flows:
- **Authentication Guards:** Automatically redirecting unauthenticated users from a premium screen back to the Login Screen.
- **Nested Navigation:** Keeping a Bottom Navigation Bar visible while the screens inside the tabs change independently.
- **Dynamic URLs:** Creating paths like `/notes/pharmacology/autonomic_nervous_system` that can be shared or linked.
- **Custom Transitions:** Applying specific animations (like sliding in from the bottom or fading) when moving between screens.

## The Role of Routing in Pharmace
In Pharmace, routing is absolutely critical due to the interconnected nature of the study materials. We will likely use **GoRouter** (the standard declarative routing package for Flutter).

Here is how routing specifically functions in our app:

### 1. The `[[Wikilinks]]` System
This is the most crucial routing feature in Pharmace. 
- When a user reads a note and sees `[[Facial Nerve]]`, tapping it triggers the router. 
- The router takes the string `"Facial Nerve"`, asks the database for its exact file path, and "pushes" a new Reading Screen onto the stack specifically loading that content. 
- Because it's pushed onto the stack, the user can hit the "Back" button to return to the original note instantly.

### 2. Subscription & Auth Guards
- When a user opens the app, the router checks their Firebase Auth state.
- If they aren't logged in `->` route to `/login`.
- If they are logged in but haven't bought a plan or are a free user trying to access premium chapters `->` route to a "Premium Upgrade" dialog.

### 3. Deep Linking & Referral Codes
- If we implement marketing links or referral codes (e.g., `pharmace://promo/BATCH2026`), the router intercepts this link when the app opens, parses the code, and routes the user directly to the sign-up page with the discount code pre-applied.

### 4. The Quiz Loop
- From the Dashboard, clicking "Take Daily Quiz" routes to the Quiz Interface.
- After the final question is answered, the router intercepts the "Finish" action, prevents the user from going "Back" into the quiz, and routes them to the `/quiz/results` screen, passing their final score as a parameter to be displayed.
