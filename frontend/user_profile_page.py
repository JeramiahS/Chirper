import streamlit

import backend.postgres_api as postgres
from frontend.post_components import render_post_card


def _render_posts(posts, empty_message, key_prefix):
    if not posts:
        streamlit.info(empty_message)
        return

    for post in posts:
        with streamlit.container(border=True):
            render_post_card(post, key_prefix)


def render_user_profile_page():
    user_id = streamlit.session_state.profile_user_id
    username = streamlit.session_state.profile_username
    is_own_profile = user_id == streamlit.session_state.user_id

    if streamlit.button("⬅️ Back to home"):
        streamlit.session_state.page = "home"
        streamlit.rerun()

    title_column, follow_column = streamlit.columns([4, 1])
    with title_column:
        streamlit.title(f"{username}'s Profile Page")
    if not is_own_profile:
        with follow_column:
            is_following = postgres.is_following_user(
                streamlit.session_state.user_id, user_id
            )
            button_label = "Unfollow" if is_following else "➕ Follow"
            if streamlit.button(
                button_label,
                key=f"follow_user_{user_id}",
                use_container_width=True,
            ):
                if is_following:
                    postgres.unfollow_user(
                        streamlit.session_state.user_id, user_id
                    )
                else:
                    postgres.follow_user(
                        streamlit.session_state.user_id, user_id
                    )
                streamlit.rerun()

    tabs = ["Posts", "Liked posts", "Comments", "Following", "Followers"]
    if is_own_profile:
        tabs.append("Bookmarks")
    profile_tabs = streamlit.tabs(tabs, key=f"profile_tabs_{user_id}")

    with profile_tabs[0]:
        posts = postgres.fetch_user_posts(user_id)
        empty_message = (
            "You have not made any posts yet."
            if is_own_profile
            else f"This user (@{username}) has not made any posts yet."
        )
        _render_posts(posts, empty_message, "profile_posts")

    with profile_tabs[1]:
        _render_posts(
            postgres.fetch_user_liked_posts(user_id),
            "You have not liked any posts yet."
            if is_own_profile
            else f"This user (@{username}) has not liked any posts yet.",
            "profile_liked",
        )

    with profile_tabs[2]:
        comments = postgres.fetch_user_comments(user_id)
        if not comments:
            streamlit.info(
                "You have not made any comments yet."
                if is_own_profile
                else f"This user (@{username}) has not made any comments yet."
            )
        else:
            for author, content in comments:
                with streamlit.container(border=True):
                    streamlit.markdown(f"**@{author} commented:**")
                    streamlit.write(content)

    with profile_tabs[3]:
        followed_users = postgres.fetch_followed_users(user_id)
        if not followed_users:
            streamlit.info(
                "You are not following anyone yet."
                if is_own_profile
                else f"@{username} is not following anyone yet."
            )
        else:
            for followed_user_id, followed_username in followed_users:
                if streamlit.button(
                    f"@{followed_username}",
                    key=f"following_user_{user_id}_{followed_user_id}",
                    type="tertiary",
                ):
                    streamlit.session_state.profile_user_id = followed_user_id
                    streamlit.session_state.profile_username = followed_username
                    streamlit.rerun()

    with profile_tabs[4]:
        followers = postgres.fetch_followers(user_id)
        if not followers:
            streamlit.info(
                "You do not have any followers yet."
                if is_own_profile
                else f"@{username} does not have any followers yet."
            )
        else:
            for follower_id, follower_username in followers:
                if streamlit.button(
                    f"@{follower_username}",
                    key=f"follower_user_{user_id}_{follower_id}",
                    type="tertiary",
                ):
                    streamlit.session_state.profile_user_id = follower_id
                    streamlit.session_state.profile_username = follower_username
                    streamlit.rerun()

    if is_own_profile:
        with profile_tabs[5]:
            _render_posts(
                postgres.fetch_user_bookmarked_posts(user_id),
                "You have not bookmarked any posts yet.",
                "profile_bookmarks",
            )
