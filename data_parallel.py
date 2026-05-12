from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Data hanya dibuat oleh process 0
if rank == 0:
    data = [1, 2, 3, 4, 5, 6, 7, 8]

    # Membagi data ke setiap process
    chunks = []
    chunk_size = len(data) // size

    for i in range(size):
        start = i * chunk_size

        # Process terakhir mengambil sisa data
        if i == size - 1:
            end = len(data)
        else:
            end = start + chunk_size

        chunks.append(data[start:end])
else:
    chunks = None

# Mengirim potongan data ke setiap process
local_data = comm.scatter(chunks, root=0)

# Setiap process menghitung kuadrat
local_result = []
for x in local_data:
    local_result.append(x * x)

# Menampilkan proses yang sedang berjalan
print(f"Process {rank} menerima data {local_data} dan menghasilkan {local_result}")

# Menggabungkan hasil kembali ke process 0
final_result = comm.gather(local_result, root=0)

# Process 0 menampilkan hasil akhir
if rank == 0:
    merged = []

    for item in final_result:
        merged.extend(item)

    print("\nHasil akhir:")
    print(merged)
