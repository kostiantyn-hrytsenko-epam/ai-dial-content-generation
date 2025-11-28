import asyncio
from io import BytesIO
from pathlib import Path

from task._models.custom_content import Attachment, CustomContent
from task._models.models import Model
from task._utils.constants import API_KEY, DIAL_URL, DIAL_CHAT_COMPLETIONS_ENDPOINT
from task._utils.bucket_client import DialBucketClient
from task._utils.model_client import DialModelClient
from task._models.message import Message
from task._models.role import Role


async def _put_image() -> Attachment:
    file_name = 'dialx-banner.png'
    image_path = Path(__file__).parent.parent.parent / file_name
    mime_type_png = 'image/png'
    # TODO:
    #  1. Create DialBucketClient
    async with DialBucketClient(API_KEY, DIAL_URL) as client:
        #  2. Open image file
        with open(image_path, 'rb') as image_file:
            #  3. Use BytesIO to load bytes of image
            bytes_content = BytesIO(image_file.read())
            #  4. Upload file with client
            attachment = await client.put_file("dialx-banner.png", mime_type_png, bytes_content)
            #  5. Return Attachment object with title (file name), url and type (mime type)
            return Attachment(title="dialx-banner.png", type=mime_type_png, url=attachment.get("url"))


async def start() -> None:
    # TODO:
    #  1. Create DialModelClient
    client = DialModelClient(DIAL_CHAT_COMPLETIONS_ENDPOINT, Model.gpt, API_KEY)
    #  2. Upload image (use `_put_image` method )
    attachment = await _put_image()
    #  3. Print attachment to see result
    print(attachment.to_dict())
    #  4. Call chat completion via client with list containing one Message:
    #    - role: Role.USER
    #    - content: "What do you see on this picture?"
    #    - custom_content: CustomContent(attachments=[attachment])
    #  ---------------------------------------------------------------------------------------------------------------
    #  Note: This approach uploads the image to DIAL bucket and references it via attachment. The key benefit of this
    #        approach that we can use Models from different vendors (OpenAI, Google, Anthropic). The DIAL Core
    #        adapts this attachment to Message content in appropriate format for Model.
    #  TRY THIS APPROACH WITH DIFFERENT MODELS!
    #  Optional: Try upload 2+ pictures for analysis
    response = client.get_completion(
        [
            Message(
                Role.USER,
                content="What do you see on this picture?",
                custom_content=CustomContent(
                    attachments=[attachment]
                )
            )
        ]
    )
    print(response.content)


asyncio.run(start())
