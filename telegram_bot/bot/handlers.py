from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from .states import TaskStates
from .api_client import APIClient
from .keyboards import main_menu_keyboard

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    
    api_client = APIClient()
    user_data = await api_client.get_or_create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name
    )
    
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я бот для управления вашими задачами ToDo.\n"
        "Выберите действие:",
        reply_markup=main_menu_keyboard()
    )

@router.message(F.text == "📋 Мои задачи")
async def show_tasks(message: Message):
    api_client = APIClient()
    tasks = await api_client.get_tasks(message.from_user.id)
    
    if not tasks:
        await message.answer("У вас пока нет задач.")
        return
    
    tasks_text = "📋 Ваши задачи:\n\n"
    for i, task in enumerate(tasks, 1):
        status_emoji = {
            'pending': '⏳',
            'in_progress': '🔄', 
            'completed': '✅',
            'cancelled': '❌'
        }.get(task['status'], '📝')
        
        tasks_text += f"{i}. {status_emoji} {task['title']}\n"
        tasks_text += f"   📅 Создана: {task['created_at'][:10]}\n"
        if task['due_date']:
            tasks_text += f"   ⏰ Срок: {task['due_date'][:10]}\n"
        if task['category']:
            tasks_text += f"   🏷️ Категория: {task['category']['name']}\n"
        tasks_text += "\n"
    
    await message.answer(tasks_text)

@router.message(F.text == "➕ Новая задача")
async def create_task_start(message: Message, state: FSMContext):
    await state.set_state(TaskStates.waiting_for_title)
    await message.answer("Введите название задачи:")

@router.message(TaskStates.waiting_for_title)
async def process_task_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(TaskStates.waiting_for_description)
    await message.answer("Введите описание задачи (или /skip):")

@router.message(Command('skip'), TaskStates.waiting_for_description)
async def skip_description(message: Message, state: FSMContext):
    await process_task_description(message, state, skip=True)

@router.message(TaskStates.waiting_for_description)
async def process_task_description(message: Message, state: FSMContext, skip=False):
    data = await state.get_data()
    
    task_data = {
        'title': data['title'],
        'description': '' if skip else message.text,
        'user_telegram_id': message.from_user.id
    }
    
    api_client = APIClient()
    result = await api_client.create_task(task_data)
    
    if result:
        await message.answer(f"✅ Задача создана!", reply_markup=main_menu_keyboard())
    else:
        await message.answer("❌ Ошибка", reply_markup=main_menu_keyboard())
    
    await state.clear()

@router.message(F.text == "🏷️ Категории")
async def show_categories(message: Message):
    api_client = APIClient()
    categories = await api_client.get_categories(message.from_user.id)
    
    if not categories:
        await message.answer("У вас пока нет категорий.")
        return
    
    categories_text = "🏷️ Ваши категории:\n\n"
    for category in categories:
        categories_text += f"• {category['name']}\n"
    
    await message.answer(categories_text)

@router.message(F.text == "ℹ️ Помощь")
async def show_help(message: Message):
    help_text = """
🤖 ToDo Bot Help

📋 Мои задачи - просмотр задач
➕ Новая задача - создать задачу
🏷️ Категории - управление категориями

/start - начать работу
/help - справка
    """
    await message.answer(help_text)
