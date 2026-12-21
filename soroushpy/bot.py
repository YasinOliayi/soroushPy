from typing import List, Union, Dict, Optional
import sys
import asyncio
import json

import httpx

from .models import Update
from .logger import logger

from .models import (WebhookInfo, User, MessageEntity, MessageId, 
                     Message, File, InputMediaVideo, InputMediaPhoto, 
                     InputMediaDocument, InputMediaAudio, InputMediaAnimation, 
                     BotCommand, BotCommandScopeChat, BotCommandScopeDefault, 
                     BotCommandScopeAllPrivateChats)

from .keyboards import InlineKeypad, Keypad, ReplyKeyboardRemove
from .exceptions import APIError, NetworkError, BaseError
from .utils.prepare_files import open_files
from .limiter import Limiter



sys.stdout.reconfigure(encoding = "utf-8")

class Client:

    def __init__(self, token: str, global_queue_maxsize : int = 5000,
                 user_queue_maxsize : int = 20, log_level : str = "INFO",
                 limit : int = 100, rate : int = 100, use_webhook : bool = False):

        self.base_url = f"https://api.splus.ir/bot{token}/"
        self.async_client = httpx.AsyncClient(timeout=httpx.Timeout(connect=10.0, read=60.0, write=60.0, pool=10.0))
        self.offset = -1
        self.handlers = []
        self.global_queue = asyncio.Queue(maxsize = global_queue_maxsize)
        self.users_queues = {}
        self.user_queue_maxsize = user_queue_maxsize
        self.workers = {}
        self.users_lock = asyncio.Lock()
        self.limiter = Limiter(limit, rate)
        self.use_webhook = use_webhook
        self._router_task = None
        self.middlewares = []


        logger.setLevel(log_level.upper())



    def on_update(self, condition = None):

        def wrapper(func):

            data = {func : condition}

            self.handlers.append(data)

            return func

        return wrapper


    def middleware(self, func):

        self.middlewares.append(func)
        return func







    def _remove_missing_arguments(self, args: Dict):

        data = {}

        for k, v in args.items():

            if k == "self" or v is None:

                continue

            data[k] = v

        return data



    async def _send_request(
        self,
        endpoint: str,
        data: dict | None = None,
        timeout: float | None = None,
        files=None,
    ) -> dict:

        await self.limiter.acquire()

        kwargs = {}
        if timeout is not None:
            kwargs["timeout"] = timeout

        try:
            response = await self.async_client.post(
                self.base_url + endpoint,
                data=data,
                files=files,
                **kwargs,
            )
        except httpx.HTTPError as e:
            raise NetworkError(str(e)) from e

        try:
            result = response.json()
        except ValueError as e:
            raise NetworkError(f"Invalid response (HTTP {response.status_code})") from e

        if result.get("ok") is not True:
            raise APIError(result.get("error_code"), result.get("description"))

        return result



    async def get_updates(self, offset: int = None, limit: int = None, timeout: int = None, allowed_updates: List = None) -> List[Update]:

      

        data = self._remove_missing_arguments(locals())

        req_timeout = timeout if isinstance(timeout, int) else 0

        response = await self._send_request("getUpdates", data, req_timeout + 5)

        return [Update(u) for u in response.get("result", [])] 


    
    async def set_webhook(
        self,
        url: str,
        certificate: str = None,
        ip_address: str = None,
        max_connections: int = None,
        allowed_updates: List[str] = None,
        drop_pending_updates: bool = None,
    ) -> bool:
        
        data = self._remove_missing_arguments(locals())

        if allowed_updates is not None:
            data["allowed_updates"] = json.dumps(allowed_updates)
     

        if certificate is not None:
            raw_cert = data.pop("certificate")
        
            async with open_files(str(raw_cert)) as cert_file:
                files = {"certificate": cert_file}
                await self._send_request("setWebhook", data, files=files)
                return True


        await self._send_request("setWebhook", data)
        return True



    async def delete_webhook(self, drop_pending_updates: bool = None):

        data = self._remove_missing_arguments(locals())

        await self._send_request("deleteWebhook", data)

        return True


    async def get_webhook_info(self) -> WebhookInfo:

        response = await self._send_request("getWebhookInfo")

        return WebhookInfo(response.get("result", {}))


    async def get_me(self) -> User:

        response = await self._send_request("getMe")

        return User(response.get("result", {}))


    async def log_out(self):

        await self._send_request("logOut")

        return True


    async def close(self):

        await self._send_request("close")

        return True



    async def send_message(
    self,
    chat_id: int,
    text: str,
    parse_mode: str = None,
    entities: List[MessageEntity] = None,
    reply_markup : Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
    disable_web_page_preview: bool = None,
    reply_to_message_id: int = None,
    allow_sending_without_reply: bool = None
) -> Message:

        data = self._remove_missing_arguments(locals())

        if entities is not None:
            data['entities'] = json.dumps([
                entity.to_dict() for entity in entities
            ])

        if reply_markup is not None:
            data['reply_markup'] = reply_markup.to_dict()

        response = await self._send_request("sendMessage", data)

        return Message(response.get('result', {}))



    async def forward_message(
        self,
        chat_id: Union[int, str],
        from_chat_id: Union[int, str],
        message_id: int,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())
        response = await self._send_request("forwardMessage", data)
        return Message(response.get("result", {}))


    async def copy_message(
        self,
        chat_id: Union[int, str],
        from_chat_id: Union[int, str],
        message_id: int,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        reply_markup : Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
    ) -> MessageId:

        
        data = self._remove_missing_arguments(locals())

        if caption_entities is not None:
            data["caption_entities"] = json.dumps([entity.to_dict() for entity in caption_entities])

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("copyMessage", data)
        return MessageId(response.get("result", {}))




   


    async def send_photo(
        self,
        chat_id: Union[int, str],
        photo: str,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: list[MessageEntity] = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
            
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if caption_entities is not None:
            data["caption_entities"] = json.dumps([entity.to_dict() for entity in caption_entities])

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            async with open_files(photo) as file_obj:
                file = {"photo" : file_obj}
                data.pop("photo", None)
                response = await self._send_request("sendPhoto", data, files=file)
        else:
            response = await self._send_request("sendPhoto", data)

   
        return Message(response.get("result", {}))
    



 


    async def send_audio(
        self,
        chat_id: Union[int, str],
        audio: str,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        duration: int = None,
        performer: str = None,
        title: str = None,
        thumb: str = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
    


        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)
       

        if caption_entities is not None:
            data["caption_entities"] = json.dumps([entity.to_dict() for entity in caption_entities])
          

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()
           

        if is_local_file:
            data.pop("audio", None)
            if thumb is not None:
                data.pop("thumb", None)
                data["thumb"] = "attach://thumb"
              
                async with open_files(audio, thumb) as (audio_file, thumb_file):
                  
                    files = {
                        "audio": audio_file,
                        "thumb": thumb_file,
                    }
                  
                    response = await self._send_request("sendAudio", data, files=files)
                    
            else:
             
                async with open_files(audio) as audio_file:
                 
                    files = {"audio": audio_file}
                   
                    response = await self._send_request("sendAudio", data, files=files)
                  
        else:
            data.pop("thumb", None)
           
            response = await self._send_request("sendAudio", data)
           

        msg = Message(response.get("result", {}))
  
        return msg



    async def send_document(
        self,
        chat_id: Union[int, str],
        document: str,
        thumb: str = None,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        disable_content_type_detection: bool = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if caption_entities is not None:
            data["caption_entities"] = json.dumps([entity.to_dict() for entity in caption_entities])
            

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("document", None)
            if thumb is not None:
                data.pop("thumb", None)
                data["thumb"] = "attach://thumb"
                async with open_files(document, thumb) as (document_file, thumb_file):
                    files = {
                        "document": document_file,
                        "thumb": thumb_file,
                    }
                    response = await self._send_request("sendDocument", data, files=files)
            else:
                async with open_files(document) as document_file:
                    files = {"document": document_file}
                    response = await self._send_request("sendDocument", data, files=files)
        else:
            data.pop("thumb", None)
            response = await self._send_request("sendDocument", data)

       
        return Message(response.get("result", {}))



    async def send_video(
        self,
        chat_id: Union[int, str],
        video: str,
        duration: int = None,
        width: int = None,
        height: int = None,
        thumb: str = None,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        supports_streaming: bool = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if caption_entities is not None:
            data["caption_entities"] = json.dumps(
                [entity.to_dict() for entity in caption_entities]
            )

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("video", None)
            if thumb is not None:
                data.pop("thumb", None)
                data["thumb"] = "attach://thumb"
                async with open_files(video, thumb) as (video_file, thumb_file):
                    files = {
                        "video": video_file,
                        "thumb": thumb_file,
                    }
                    response = await self._send_request("sendVideo", data, files=files)
            else:
                async with open_files(video) as video_file:
                    files = {"video": video_file}
                    response = await self._send_request("sendVideo", data, files=files)
        else:
            data.pop("thumb", None)
            response = await self._send_request("sendVideo", data)

        return Message(response.get("result", {}))



    async def send_animation(
        self,
        chat_id: Union[int, str],
        animation: str,
        duration: int = None,
        width: int = None,
        height: int = None,
        thumb: str = None,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:

        
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if caption_entities is not None:
            data["caption_entities"] = json.dumps(
                [entity.to_dict() for entity in caption_entities]
            )

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("animation", None)
            if thumb is not None:
                data.pop("thumb", None)
                data["thumb"] = "attach://thumb"
                async with open_files(animation, thumb) as (animation_file, thumb_file):
                    files = {
                        "animation": animation_file,
                        "thumb": thumb_file,
                    }
                    response = await self._send_request("sendAnimation", data, files=files)
            else:
                async with open_files(animation) as animation_file:
                    files = {"animation": animation_file}
                    response = await self._send_request("sendAnimation", data, files=files)
        else:
            data.pop("thumb", None)
            response = await self._send_request("sendAnimation", data)

        return Message(response.get("result", {}))



    async def send_voice(
        self,
        chat_id: Union[int, str],
        voice: str,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        duration: int = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if caption_entities is not None:
            data["caption_entities"] = json.dumps(
                [entity.to_dict() for entity in caption_entities]
            )

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("voice", None)
            async with open_files(voice) as voice_file:
                files = {"voice": voice_file}
                response = await self._send_request("sendVoice", data, files=files)
        else:
            response = await self._send_request("sendVoice", data)

        return Message(response.get("result", {}))



    async def send_video_note(
        self,
        chat_id: Union[int, str],
        video_note: str,
        duration: int = None,
        length: int = None,
        thumb: str = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
        is_local_file: bool = False,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("video_note", None)
            if thumb is not None:
                data.pop("thumb", None)
                data["thumb"] = "attach://thumb"
                async with open_files(video_note, thumb) as (video_note_file, thumb_file):
                    files = {
                        "video_note": video_note_file,
                        "thumb": thumb_file,
                    }
                    response = await self._send_request("sendVideoNote", data, files=files)
            else:
                async with open_files(video_note) as video_note_file:
                    files = {"video_note": video_note_file}
                    response = await self._send_request("sendVideoNote", data, files=files)
        else:
            data.pop("thumb", None)
            response = await self._send_request("sendVideoNote", data)

        return Message(response.get("result", {}))



    async def send_location(
        self,
        chat_id: Union[int, str],
        latitude: float,
        longitude: float,
        horizontal_accuracy: float = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("sendLocation", data)

        return Message(response.get("result", {}))



    async def send_contact(
        self,
        chat_id: Union[int, str],
        phone_number: str,
        first_name: str,
        last_name: str = None,
        vcard: str = None,
        reply_markup: Union[ReplyKeyboardRemove, Keypad, InlineKeypad] = None,
    ) -> Message:
        
        data = self._remove_missing_arguments(locals())

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("sendContact", data)

        return Message(response.get("result", {}))



    async def get_file(self, file_id: str) -> File:

        payload = {"file_id": file_id}
        response = await self._send_request("getFile", payload)

        return File(response.get("result", {}))



    async def answer_callback_query(
        self,
        callback_query_id: str,
        text: str = None,
        show_alert: bool = None,
        url: str = None,
        cache_time: int = None,
    ) -> bool:
        
        data = self._remove_missing_arguments(locals())
        await self._send_request("answerCallbackQuery", data)


        return True



    async def edit_message_text(
        self,
        chat_id: Union[int, str] = None,
        message_id: int = None,
        text: str = None,
        parse_mode: str = None,
        entities: List[MessageEntity] = None,
        reply_markup: InlineKeypad = None,
        disable_web_page_preview: bool = None,
    ) -> Union[Message, bool]:
        
        data = self._remove_missing_arguments(locals())

        if entities is not None:
            data["entities"] = json.dumps(
                [entity.to_dict() for entity in entities]
            )

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("editMessageText", data)

        raw_result = response.get("result")

        if isinstance(raw_result, dict):
            return Message(raw_result)

        return True


    async def edit_message_caption(
        self,
        chat_id: Union[int, str] = None,
        message_id: int = None,
        inline_message_id: str = None,
        caption: str = None,
        parse_mode: str = None,
        caption_entities: List[MessageEntity] = None,
        reply_markup: InlineKeypad = None,
    ) -> Union[Message, bool]:

        data = self._remove_missing_arguments(locals())

        if caption_entities is not None:
            data["caption_entities"] = json.dumps(
                [entity.to_dict() for entity in caption_entities]
            )

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("editMessageCaption", data)

        raw_result = response.get("result")

        if isinstance(raw_result, dict):
            return Message(raw_result)

        return True

    



    async def edit_message_reply_markup(
        self,
        chat_id: Union[int, str] = None,
        message_id: int = None,
        inline_message_id: str = None,
        reply_markup: InlineKeypad = None,
    ) -> Union[Message, bool]:

        data = self._remove_missing_arguments(locals())

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        response = await self._send_request("editMessageReplyMarkup", data)

        raw_result = response.get("result")

        if isinstance(raw_result, dict):
            return Message(raw_result)

        return True



    async def delete_message(
        self,
        chat_id: Union[int, str],
        message_id: int,
    ) -> bool:

        data = {
            "chat_id": chat_id,
            "message_id": message_id,
        }

        await self._send_request("deleteMessage", data)

        return True




    async def send_sticker(
        self,
        chat_id: Union[int, str],
        sticker: str,
        reply_markup: Union[InlineKeypad, Keypad, ReplyKeyboardRemove] = None,
        is_local_file: bool = False,
    ) -> Message:

        data = self._remove_missing_arguments(locals())
        data.pop("is_local_file", None)

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        if is_local_file:
            data.pop("sticker", None)
            async with open_files(sticker) as sticker_file:
                files = {"sticker": sticker_file}
                response = await self._send_request("sendSticker", data, files=files)
        else:
            response = await self._send_request("sendSticker", data)

        return Message(response.get("result", {}))





    async def send_media_group(
        self,
        chat_id: Union[int, str],
        media: List[Union[InputMediaAudio, InputMediaDocument, InputMediaPhoto, InputMediaVideo]],
        ) -> List[Message]:

        
        if not 2 <= len(media) <= 10:
            raise ValueError("media must contain between 2 and 10 items.")

        if not all(type(item) is type(media[0]) for item in media):
            raise TypeError("All media items must be of the same type.")


        media_payload, file_paths, attach_names = [], [], []

        for index, item in enumerate(media):

            item_dict = item.to_dict()
            if item.is_local_file == True:

                item_dict["media"] = f"attach://{str(index)}"
                file_paths.append(item.media)
                attach_names.append(str(index))

            media_payload.append(item_dict)

        data = {"chat_id": chat_id, "media": json.dumps(media_payload)}

        if file_paths:
            
            async with open_files(*file_paths) as opened:
                opened_files = opened if isinstance(opened, list) else [opened]
                response = await self._send_request(
                    "sendMediaGroup",
                    data,
                    files=dict(zip(attach_names, opened_files)),
                )
        else:
            response = await self._send_request("sendMediaGroup", data)

        return [Message(msg) for msg in response.get("result", [])]







    async def edit_message_media(
        self,
        media: Union[InputMediaAudio, InputMediaDocument, InputMediaPhoto, InputMediaVideo, InputMediaAnimation],
        chat_id: Union[int, str] = None,
        message_id: int = None,
        reply_markup: InlineKeypad = None,
    ) -> Union[Message, bool]:

        if not media.is_local_file:
            raise ValueError("media must be a local file; set is_local_file to True.")

        data = self._remove_missing_arguments(locals())

        media_dict = media.to_dict()
        media_dict["media"] = "attach://media"
        data["media"] = json.dumps(media_dict)

        if reply_markup is not None:
            data["reply_markup"] = reply_markup.to_dict()

        async with open_files(media.media) as f:
            response = await self._send_request("editMessageMedia", data, files={"media": f})

        result = response.get("result")
        return Message(result) if isinstance(result, dict) else True





    async def set_my_commands(
        self,
        commands: List[BotCommand],
        scope: Union[BotCommandScopeAllPrivateChats, BotCommandScopeChat, BotCommandScopeDefault] = None,
        language_code: Optional[str] = None,
    ) -> bool:
        
        if len(commands) > 100:
            raise ValueError("commands cannot contain more than 100 items.")

        data = {
            "commands": json.dumps([cmd.to_dict() for cmd in commands]),
        }

        if scope is not None:
            data["scope"] = json.dumps(scope.to_dict())
        if language_code is not None:
            data["language_code"] = language_code

        response = await self._send_request("setMyCommands", data)
        return bool(response)


    async def delete_my_commands(
        self,
        scope: Union[BotCommandScopeAllPrivateChats, BotCommandScopeChat, BotCommandScopeDefault] = None,
        language_code: Optional[str] = None,
    ) -> bool:
        data = {}

        if scope is not None:
            data["scope"] = json.dumps(scope.to_dict())
        if language_code is not None:
            data["language_code"] = language_code

        response = await self._send_request("deleteMyCommands", data)
        return bool(response)


    async def get_my_commands(
        self,
        scope: Union[BotCommandScopeAllPrivateChats, BotCommandScopeChat, BotCommandScopeDefault] = None,
        language_code: Optional[str] = None,
    ) -> List[BotCommand]:
        
        data = {}

        if scope is not None:
            data["scope"] = json.dumps(scope.to_dict())
        if language_code is not None:
            data["language_code"] = language_code

        response = await self._send_request("getMyCommands", data)
       

        return [
            BotCommand(
                command=item["command"],
                description=item["description"],
            )
            for item in response.get("result", [])
        ]




    
    async def router(self):

        while True:

            try:

                update : Update = await self.global_queue.get()


                if update.user_id is None:
                    await self.process_update(update)
                    continue

                user_id = str(update.user_id)


                async with self.users_lock:

                    user_queue : asyncio.Queue = self.users_queues.get(user_id)

                    if user_queue is None:

                        self.users_queues[user_id] = asyncio.Queue(maxsize = self.user_queue_maxsize)

                        user_queue = self.users_queues[user_id]



                    try:

                        user_queue.put_nowait(update)

                    except asyncio.QueueFull:

                        logger.warning(
                            "Update dropped for user %s because their queue is full.",
                            user_id
                        )
                        continue


                    worker = self.workers.get(user_id)

                    if worker is None or worker.done():

                        self.workers[user_id] = asyncio.create_task(
                            self.worker(user_id, user_queue)
                        )

            finally:

                self.global_queue.task_done()




    async def worker(self, user_id, queue):


        while True:

            try:

                update = await asyncio.wait_for(queue.get(), 200)

                try:
                
                    await self.process_update(update)

                finally:
                    queue.task_done()




            except asyncio.TimeoutError:


                async with self.users_lock:

                    if (
                        self.users_queues.get(user_id) is queue
                        and queue.empty()
                        and self.workers.get(user_id) is asyncio.current_task()
                    ):

                        self.workers.pop(user_id, None)
                        self.users_queues.pop(user_id, None)


                        logger.info(
                            "User %s timed out. Their queue has been removed.",
                            user_id
                        )

                        return



    async def process_update(self, update: Update):

        try:
            async def dispatch():
                for handler in self.handlers:
                    for func, condition in handler.items():
                        if condition is None or await condition(update):
                            await func(update)
                            return

            async def run(index: int):
                if index < len(self.middlewares):
                    async def call_next():
                        await run(index + 1)

                    await self.middlewares[index](update, call_next)
                else:
                    await dispatch()

            await run(0)

        except Exception:
            logger.exception("An error occurred while processing update.")


    async def _check_connection(self):

        while True:

            try:

                data = await self.get_me()

                logger.info("@%s is ready to use", data.username)
                return

            
            except BaseError:

                logger.warning("Connection failed. Retrying in 4 seconds...")
                await asyncio.sleep(4)


    async def _delete_webhook_for_long_polling(self):

        try:

            await self.delete_webhook()

        except BaseError:

            logger.warning(
                "Failed to delete the webhook before starting long polling. "
                "If a webhook is still active, you may not receive any updates.",
                 exc_info=True
            )
      


    async def run(
        self,
        timeout: int = 15,
        sleep: float = 0.7,
        webhook_path: str = "/webhook",
        webhook_port: int = 8000,
        webhook_host: str = "0.0.0.0",
        ) -> None:

        if self.use_webhook and not webhook_path.startswith("/"):
            raise ValueError("Invalid webhook_path: it must start with '/'.")

        await self._check_connection()

        self._router_task = asyncio.create_task(self.router())

        try:
            if self.use_webhook:
                await self._run_webhook(webhook_path, webhook_host, webhook_port)
            else:
                await self._delete_webhook_for_long_polling()
                await self._run_polling(timeout, sleep)
        finally:
            self._router_task.cancel()
            try:
                await self._router_task
            except asyncio.CancelledError:
                pass
            await self.async_client.aclose()


    async def _run_polling(self, timeout: int, sleep: float) -> None:

        while True:
            try:
                data = await self.get_updates(offset=self.offset, timeout=timeout)

                if not data:
                    await asyncio.sleep(sleep)
                    continue

                for update in data:
                    if self.global_queue.full():
                        logger.warning("Global queue is full. Updates may be delayed.")

                    await self.global_queue.put(update)
                    self.offset = update.update_id + 1

            except APIError as e:
                logger.error("Bot API error: [%d] %s", e.error_code, e.description)
                await asyncio.sleep(2)

            except NetworkError:
                logger.exception("Network error")
                await asyncio.sleep(2)

            except Exception:
                logger.exception("Unexpected error while fetching updates")
                await asyncio.sleep(2)



    async def _run_webhook(self, path: str, host: str, port: int) -> None:

        from fastapi import FastAPI, Request
        from fastapi.responses import JSONResponse
        import uvicorn

        app = FastAPI()

        @app.post(path)
        async def handle_webhook(request: Request):

            try:
                update = Update(await request.json())
            except Exception:
                logger.exception("Invalid webhook request body")
                return JSONResponse(
                    status_code=400,
                    content={"ok": False, "description": "Invalid request body"},
                )

            if self.global_queue.full():
                logger.warning("Global queue is full. Updates may be delayed or blocked.")

            await self.global_queue.put(update)
            return {"ok": True}

        config = uvicorn.Config(app, host=host, port=port, log_level="warning")
        uvicorn_server = uvicorn.Server(config)

        await uvicorn_server.serve()