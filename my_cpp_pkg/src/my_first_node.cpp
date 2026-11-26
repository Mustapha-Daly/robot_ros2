#include "rclcpp/rclcpp.hpp"


int main ( int argc, char**argv)
{ 
    rclcpp::int(argc,argv);
    auto node = std:: make_shared<rclcpp::Node>();
    RCLCPP_INFO (node-> get_logger(),"Hello w");
    rclcpp:: shutdown();
    return 0;


 }