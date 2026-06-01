""" Проба тестов по методологии tdd """

import pytest
import os

from task_2.task_2 import ya_disk_create_folder
from dotenv import load_dotenv

# Функция будет принимать auth, path
# На выход -> status.code

# Код 200 - создание папки и проверка что она существует
# Код 401 - не авторизован  - неправильный токен
# Код 404 - не удалось найти запрошенный ресурс - некорректный path
# Код 409 - ресурс {path} уже существует

load_dotenv()
ya_token = os.getenv('YA_TOKEN')

def test_correct_ya_disk_create_folder():
    assert ya_disk_create_folder(ya_token, 'testim_hw') == 200 # type: ignore

def test_non_auth_ya_disk_create_folder():
    assert ya_disk_create_folder('token', 'testim_hw2') == 401

def test_incorrect_path_ya_disk_create_folder():
    assert ya_disk_create_folder(ya_token, '//gh//') == 404 # type: ignore

def test_existing_path_ya_disk_create_folder():
    assert ya_disk_create_folder(ya_token, 'testim_hw') == 409 # type: ignore
