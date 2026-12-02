# Chirper

Chirper is a small-scale social media platform intended to follow X's, formerly Twitter, user experience.

The core of the user experience are text-based posts, called "Chirps". Users may post and interact with other users' "Chirps" as well as interact with other users directly through the app.

<img width="1920" height="1080" alt="Screenshot 2026-11-29 110747" src="https://github.com/user-attachments/assets/a98ba573-657c-4b4c-a801-9f9750fe18a8" />

<img width="1920" height="1080" alt="Screenshot 2026-11-29 110803" src="https://github.com/user-attachments/assets/ea9858b2-a789-4bed-806b-074a92445a52" />

<img width="1920" height="1080" alt="Screenshot 2026-11-29 122103" src="https://github.com/user-attachments/assets/7fcf21c2-4831-4206-9973-80d613666183" />

<img width="1920" height="1080" alt="Screenshot 2026-11-29 122239" src="https://github.com/user-attachments/assets/864d275a-70f4-4820-8d3b-03b58c0480e8" />

## UX Features

* Posts from other users are automatically delivered to the user's feed after logging in
* All users may create posts, called "Chirps"
* Users may like, comment on, repost, and bookmark other users "Chirps"
* Each "Chirp" has a counter for the number of likes, comments, reposts, and bookmarks it has received
* Users may follow other users
* Users can search for other users by their usernames
* A users' username is clickable no matter where it appears in the application, and clicking it will take you to the users' profile page
* All users have a profile page.
  * Every user can see each other's likes, comments, posts, reposts, followed users, and users that follow the profile page's owner.
  * A user's bookmarked "Chirps" can be found on their own profile page. Bookmarks are private and show only to their owners.

## How the Application Works

* The application was built using only the Python programming language
  * The [Streamlit](https://streamlit.io/) web interface framework was used for the application's front end
  * The [psycopg](https://pypi.org/project/psycopg/) library was used to interact with the single Postgres database the application uses to store all of its data.
* User authentication is performed using only simple username/password checking. A user with a matching input username is pulled from the database, and if the input password matches the database user's password, the user is logged in.
* Other users' "Chirps" are fetched and loaded in automatically for the user's home feed.
* All posts are unique and can be identified with a post ID
  * This allows any user to like, comment, repost, or bookmark a post
* All like, comment, repost, and bookmark counters for all posts are retrieved immediately upon log-in.
* Each users profile page is unique and all users are identified with the users' database ID.
  * This allows the application to render a users' own likes, comments, "Chirps", list of users the page owner follows, and list of users that follow the page owner on their profile page.
  
