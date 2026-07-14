

fruits=("Apple" "Banana" "Cherry")
for fruit in "${fruits[@]}"; do
  echo "$fruit"
done



for i in {1..3}; do
  echo "Count: $i"
done


counter=0
while [ $counter -lt 5 ]; do
    echo "$counter"
    ((counter++))
  done



