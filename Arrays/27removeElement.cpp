#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int removeElement(vector<int>& nums, int val) {
        int slow = 0;

        for (int fast = 0; fast < (int)nums.size(); fast++) {
            if (nums[fast] != val) {
                nums[slow] = nums[fast];
                slow = slow + 1;
            }
        }

        return slow;
    }
};

int main() {
    vector<int> nums = {3, 2, 2, 3};
    int val = 3;

    Solution sol;
    int newLength = sol.removeElement(nums, val);

    cout << "new length: " << newLength << endl;
    cout << "array after removal: ";
    for (int i = 0; i < newLength; i++) {
        cout << nums[i] << " ";
    }
    cout << endl;

    return 0;
}