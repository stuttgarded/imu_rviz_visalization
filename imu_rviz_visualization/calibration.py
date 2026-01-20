import smbus
import time
from imusensor.MPU9250 import MPU9250
import os 

def run_check_bus_id(): 
    MPU9250_ADDRESS = 0x68
    INT_PIN_CFG = 0x37
    AK8963_ADDRESS = 0x0C
    AK8963_ASAX = 0x10
    AK8963_ASAY = 0x11
    AK8963_ASAZ = 0x12

    bus = None
    try:
        for bus_num in range(6):
            try:
                bus = smbus.SMBus(bus_num)
                who_am_i = bus.read_byte_data(MPU9250_ADDRESS, 0x75)
                print(f"Found MPU9250 on bus {bus_num}, WHO_AM_I: 0x{who_am_i:02x}")
                bus.write_byte_data(MPU9250_ADDRESS, INT_PIN_CFG, 0x02)
                time.sleep(0.1)
                asa_x = bus.read_byte_data(AK8963_ADDRESS, AK8963_ASAX)
                asa_y = bus.read_byte_data(AK8963_ADDRESS, AK8963_ASAY)
                asa_z = bus.read_byte_data(AK8963_ADDRESS, AK8963_ASAZ)
                print(f"Magnetometer ASAX: {asa_x}, ASAY: {asa_y}, ASAZ: {asa_z}")
                break
            except Exception as e:
                print(f"Error on bus {bus_num}: {e}")
                bus = None

        if bus is None:
            print("MPU9250 not found. Check wiring!")
    except Exception as e:
        print(f"Unhandled error: {e}")
    finally:
        if bus:
            bus.close()


def run_calibration(bus_id): 
    address = 0x68
    bus = smbus.SMBus(bus_id)
    imu = MPU9250.MPU9250(bus, address)
    imu.begin()

    print ("Accel calibration starting")
    imu.caliberateAccelerometer()
    print ("Accel calibration Finisehd")
    print (imu.AccelBias)
    print (imu.Accels)

    print ("Mag calibration starting")
    time.sleep(2)
    # imu.caliberateMagApprox()
    imu.caliberateMagPrecise()
    print ("Mag calibration Finished")
    print (imu.MagBias)
    print (imu.Magtransform)
    print (imu.Mags)
    
    dirName = os.path.dirname(__file__)
    calib_dir = os.path.join(dirName, 'calib')
    os.makedirs(calib_dir, exist_ok=True)

    calib_file_path = os.path.join(calib_dir, 'calib.json')
    imu.saveCalibDataToFile(calib_file_path)

if __name__ == '__main__': 
    run_check_bus_id() 
    run_calibration(5)