#! start init
#! end accept
#! fill *

# Handles unequal Binary Strings
# Rejects if not equal (though it was not necessary ig)


go_left 0 0 L go_left
go_left 1 1 L go_left
go_left X X L go_left
go_left c c L go_left
go_left * * R read_w1

init 0 0 L go_left
init 1 1 L go_left
init X X L go_left
init c c L go_left
init * * R read_w1


read_w1 X X R read_w1
read_w1 0 X N carry_w1_real0
read_w1 1 X N carry_w1_real1
read_w1 c c N carry_w1_end
read_w1 * * N reject


carry_w1_real0 X X N seek_w2_w1real0
carry_w1_real0 c c N seek_w2_w1real0
carry_w1_real1 X X N seek_w2_w1real1
carry_w1_real1 c c N seek_w2_w1real1
carry_w1_end c c N seek_w2_w1end
carry_w1_end X X N seek_w2_w1end


seek_w2_w1real0 0 0 R seek_w2_w1real0
seek_w2_w1real0 1 1 R seek_w2_w1real0
seek_w2_w1real0 X X R seek_w2_w1real0
seek_w2_w1real0 c c R read_w2_w1real0

seek_w2_w1real1 0 0 R seek_w2_w1real1
seek_w2_w1real1 1 1 R seek_w2_w1real1
seek_w2_w1real1 X X R seek_w2_w1real1
seek_w2_w1real1 c c R read_w2_w1real1

seek_w2_w1end 0 0 R seek_w2_w1end
seek_w2_w1end 1 1 R seek_w2_w1end
seek_w2_w1end X X R seek_w2_w1end
seek_w2_w1end c c R read_w2_w1end


read_w2_w1real0 X X R read_w2_w1real0
read_w2_w1real0 0 X N w1real0_w2real0
read_w2_w1real0 1 X N w1real0_w2real1
read_w2_w1real0 c c N w1real0_w2end

read_w2_w1real1 X X R read_w2_w1real1
read_w2_w1real1 0 X N w1real1_w2real0
read_w2_w1real1 1 X N w1real1_w2real1
read_w2_w1real1 c c N w1real1_w2end

read_w2_w1end X X R read_w2_w1end
read_w2_w1end 0 X N w1end_w2real0
read_w2_w1end 1 X N w1end_w2real1
read_w2_w1end c c N w1end_w2end


w1real0_w2real0 X X N seek_output_0
w1real0_w2real1 X X N seek_output_1
w1real0_w2end c c N reject

w1real1_w2real0 X X N seek_output_1
w1real1_w2real1 X X N seek_output_0
w1real1_w2end c c N reject

w1end_w2real0 X X N reject
w1end_w2real1 X X N reject


seek_output_0 1 1 R seek_output_0
seek_output_0 0 0 R seek_output_0
seek_output_0 X X R seek_output_0
seek_output_0 c c R skip_to_end_0

skip_to_end_0 0 0 R skip_to_end_0
skip_to_end_0 1 1 R skip_to_end_0
skip_to_end_0 * 0 N go_left

seek_output_1 0 0 R seek_output_1
seek_output_1 1 1 R seek_output_1
seek_output_1 X X R seek_output_1
seek_output_1 c c R skip_to_end_1

skip_to_end_1 0 0 R skip_to_end_1
skip_to_end_1 1 1 R skip_to_end_1
skip_to_end_1 * 1 N go_left