import java.util.*;

class Solution {
    public int minSwapsCouples(int[] row) {
        Map<Integer, Integer> pos = new HashMap<>();
        for (int i = 0; i < row.length; i++) {
            pos.put(row[i], i);
        }

        int swaps = 0;

        for (int i = 0; i < row.length; i += 2) {
            int first = row[i];
            int second = first ^ 1; // partner

            if (row[i + 1] != second) {
                int partnerIdx = pos.get(second);

                // swap row[i+1] with row[partnerIdx]
                int temp = row[i + 1];
                row[i + 1] = row[partnerIdx];
                row[partnerIdx] = temp;

                // update positions in map
                pos.put(row[partnerIdx], partnerIdx);
                pos.put(row[i + 1], i + 1);

                swaps++;
            }
        }

        return swaps;
    }
}
