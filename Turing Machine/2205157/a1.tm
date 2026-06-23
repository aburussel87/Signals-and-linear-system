#! start init
#! end accept
#! fill *


init a X R seek_b
init X X R init_seen_x
init b b N reject
init c c N reject
init d d N reject
init * * N reject


init_seen_x X X R init_seen_x
init_seen_x a X R seek_b
init_seen_x b B R seek_d2
init_seen_x c c N reject
init_seen_x d d N reject
init_seen_x * * N reject

# Seek b for current a before seeking c ( catches order mismatch )
seek_b a a R seek_b
seek_b X X R seek_b
seek_b Y Y R seek_b
seek_b b b R seek_c      
seek_b c c N reject       
seek_b d d N reject       
seek_b * * N reject

# Seek corresponding c for current a/b pair
seek_c a a R seek_c
seek_c X X R seek_c
seek_c Y Y R seek_c
seek_c b b R seek_c       
seek_c c Y L go_left      
seek_c d d N reject       
seek_c * * N reject

# Go back left to find next unmarked a
go_left a a L go_left
go_left X X L go_left
go_left Y Y L go_left
go_left b b L go_left
go_left B B L go_left
go_left c c L go_left
go_left d d L go_left
go_left * * R init


# Phase 2: 
init_phase2 X X R init_phase2
init_phase2 Y Y R init_phase2
init_phase2 b B R seek_d2        
init_phase2 B B R init_phase2
init_phase2 D D R init_phase2
init_phase2 c c N reject
init_phase2 d d N reject
init_phase2 * * R check_done      

# Seek corresponding d (skip over any X or Y markers)
seek_d2 X X R seek_d2
seek_d2 Y Y R seek_d2
seek_d2 b b R seek_d2             
seek_d2 B B R seek_d2             
seek_d2 D D R seek_d2             
seek_d2 d D L go_left2            
seek_d2 a a N reject
seek_d2 c c N reject
seek_d2 * * N reject

# Go back left to find next unmarked b
go_left2 b b L go_left2
go_left2 B B L go_left2
go_left2 Y Y L go_left2
go_left2 D D L go_left2
go_left2 X X L go_left2
go_left2 a a L go_left2
go_left2 c c L go_left2
go_left2 * * R init_phase2



check_done X X R check_done
check_done Y Y R check_done
check_done B B R check_done
check_done D D R check_done
check_done * * N accept
check_done a a N reject
check_done b b N reject
check_done c c N reject
check_done d d N reject
