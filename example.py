import requests
proxy = "http://103.146.38.7:1111"
proxies = {
    "http": proxy,
    "https": proxy,
}


from TikTokApi import TikTokApi
import asyncio
import os

# Ambil ms_token dari environment variable (wajib login dulu di tiktok.com dan ambil cookie "msToken")
ms_token = os.environ.get("ms_token", "verify_me0zl6gf_pRqyGCcX_yflf_4sef_ApGU_N5ZDM1NPjfyo")

async def trending_videos():
    async with TikTokApi() as api:
        # Inisialisasi sesi dengan ms_token dan browser
        await api.create_sessions(
            ms_tokens=[ms_token],
            num_sessions=1,
            sleep_after=3,
            browser=os.getenv("TIKTOK_BROWSER", "chromium")  # default: chromium
        )

        # Ambil video trending (pakai async iterator)
        async for video in api.trending.videos(count=5):
            print(video)
            print(video.as_dict)



async def get_video_example():
    async with TikTokApi() as api:
        try:
            await api.create_sessions(ms_tokens=[ms_token], num_sessions=1, sleep_after=3, browser=os.getenv("TIKTOK_BROWSER", "chromium"))
            video = api.video(
                url="https://www.tiktok.com/@davidteathercodes/video/7074717081563942186"
            )

            async for related_video in video.related_videos(count=10):
                print(related_video)
                print(related_video.as_dict)

            video_info = await video.info()  # is HTML request, so avoid using this too much
            print(video_info)
            video_bytes = await video.bytes()
            with open("video.mp4", "wb") as f:
                f.write(video_bytes)
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(get_video_example())

