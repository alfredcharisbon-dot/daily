import java.util.Arrays;

class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {

        int m = nums1.length, n = nums2.length;
        int[] merged = new int[m + n];

        // copy the two inputs back‑to‑back
        System.arraycopy(nums1, 0, merged, 0, m);
        System.arraycopy(nums2, 0, merged, m, n);

        // ensure the whole array is sorted
        Arrays.sort(merged);

        int len = merged.length;

        // odd length → single middle element
        if (len % 2 == 1) {
            return merged[len / 2];
        }

        // even length → average of the two middle elements
        return (merged[len / 2] + merged[len / 2 - 1]) / 2.0;
    }
}
