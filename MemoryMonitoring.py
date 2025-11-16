import time
import random
import psutil

MEMORY_THRESHOLD_MB = 1024

def generate_load():
    load_list = []
    for _ in range(1000000):
        load_list.append(random.random())
    return load_list

def monitor_memory(interval=1):
    start_time = time.time()
    max_mem_usage = 0
    total_mem_increase = 0
    prev_mem_usage = None
    
    try:
        while True:
            current_mem_usage = psutil.Process().memory_info().rss / (1024 * 1024)
            
            if prev_mem_usage is not None:
                mem_increase = current_mem_usage - prev_mem_usage
                total_mem_increase += mem_increase
            
            max_mem_usage = max(max_mem_usage, current_mem_usage)
            
            elapsed_time = time.time() - start_time
            avg_mem_increase_per_second = total_mem_increase / elapsed_time if elapsed_time > 0 else 0
            
            print(f"Время: {elapsed_time:.2f} с")
            print(f"Текущая нагрузка на память: {current_mem_usage:.2f} MB")
            print(f"Максимальная нагрузка на память: {max_mem_usage:.2f} MB")
            print(f"Среднее увеличение памяти/секунду: {avg_mem_increase_per_second:.2f} MB/с")
            print("-" * 50)
            
            if current_mem_usage >= MEMORY_THRESHOLD_MB:
                print("\n!!! ПРЕДУПРЕЖДЕНИЕ !!!")
                print("Превышен порог допустимого потребления памяти!")
                print("=" * 50)
            
            prev_mem_usage = current_mem_usage
            generate_load()
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\nМониторинг остановлен пользователем")
        print(f"Итоговая статистика:")
        print(f"Максимальное потребление памяти: {max_mem_usage:.2f} MB")
        print(f"Общее время работы: {elapsed_time:.2f} с")

if __name__ == "__main__":
    print("Запуск мониторинга потребления памяти...")
    print(f"Порог предупреждения: {MEMORY_THRESHOLD_MB} MB")
    print("Для остановки нажмите Ctrl+C")
    print("=" * 50)
    monitor_memory()