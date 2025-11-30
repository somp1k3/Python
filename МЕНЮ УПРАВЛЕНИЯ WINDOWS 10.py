import os
import subprocess

def open_system_location():
    """Меню для открытия системных файлов и папок"""
    
    locations = {
        '1': ("Панель управления", "control"),
        '2': ("Диспетчер устройств", "devmgmt.msc"),
        '3': ("Сетевые подключения", "ncpa.cpl"),
        '4': ("Диспетчер задач", "taskmgr"),
        '5': ("Командная строка", "cmd"),
        '6': ("PowerShell", "powershell"),
        '7': ("Редактор реестра", "regedit"),
        '8': ("Просмотр событий", "eventvwr.msc"),
        '9': ("Системные свойства", "sysdm.cpl"),
        '10': ("Параметры Windows", "start ms-settings:"),
        '11': ("Проводник (C:\\)", 'explorer "C:\\"'),
        '12': ("Папка Windows", 'explorer "C:\\Windows"'),
        '13': ("Папка System32", 'explorer "C:\\Windows\\System32"'),
        '14': ("Временные файлы", f'explorer "{os.environ["TEMP"]}"'),
        '15': ("Документы", f'explorer "{os.path.expanduser("~\\Documents")}"'),
        '0': ("Выход", None)
    }
    
    while True:
        print("\n" + "="*60)
        print("МЕНЮ УПРАВЛЕНИЯ WINDOWS 10 - СИСТЕМНЫЕ ФАЙЛЫ И ПАПКИ")
        print("="*60)
        
        # Вывод меню
        for key in sorted(locations.keys(), key=lambda x: int(x) if x != '0' else 999):
            description, _ = locations[key]
            print(f"{key:>2}. {description}")
        
        choice = input("\nВыберите пункт меню: ").strip()
        
        if choice == '0':
            print("Выход из программы...")
            break
        elif choice in locations:
            description, command = locations[choice]
            print(f"Запуск: {description}")
            
            try:
                if command:
                    if command.startswith('explorer'):
                        subprocess.Popen(command, shell=True)
                    else:
                        os.system(command)
                    print("✓ Команда выполнена успешно")
                else:
                    print("✗ Команда не определена")
            except Exception as e:
                print(f"✗ Ошибка при выполнении: {str(e)}")
        else:
            print("❌ Неверный выбор! Попробуйте снова.")

if __name__ == "__main__":
    open_system_location()