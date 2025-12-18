import json
import os
import sys
# Custom Exception for validation Errors
class ValueCustomError(ValueError):
    """
    Custom exception for validation errors un Activity class.
    """
    pass
class Activity:
    """ 
    This class represents a single scheduled event.
    This class will use encapsulation for protection of data.
    """ 
    def __init__(self, name, time, security_level, estimated_cost):
        # Private Attribute (Data Hiding via Name Mangling)
        # Security level should only be changed via the validated setter method 
        self.__name = name # Data type (str)
        self.__time = time # Data type(str)
        self.__security_level = 0 # Initialized to 0 to be changed via the validated setter method
        self.__estimated_cost = estimated_cost

        # Private, Derived attribute  
        # This status is based on the security level, not set directle by the user
        self.__need_escort = False 

        # Use the controlled setter method for validation
        self.security_level = security_level
        self.estimated_cost = estimated_cost
        self._update_escort_status()

    # ----Access control: The @property Decorator (Getter)-----
    @property
    def security_level(self):
        """This functioin returns the value of the risk level"""
        return self.__security_level
    
    @property
    def estimated_cost(self):
        """Returns the estimated cost for the trip"""
        return self.__estimated_cost
    
    @property
    def name(self):
        """
        This functiond returns the name of the client.
        its a read-only äccess to the client name 
        """
        return self.__name
    
    @property
    def time(self):
        """Returns the time of the trip."""
        return self.__time
    

    @security_level.setter
    def security_level(self,new_rating):
        """
        Controlled Access Point: Validates the data before updating
        the internal state. Prevents invalid data
        """
        if not isinstance(new_rating, int) or not (1 <= new_rating <= 5):
            raise ValueCustomError(
                f"Security level must be an integer between 1 and 5(got{new_rating})"
            ) 
        self.__security_level = new_rating
        self._update_escort_status()# Internal method to update derived state
        
    @estimated_cost.setter
    def estimated_cost(self, cost):
        """ This function amakes sure the amount is not a negative number."""
        if not isinstance(cost,(float, int)) or cost < 0:
            raise ValueCustomError(
                f"Trip cost must be a non-negative number (got{cost})"
            )
        self.__estimated_cost = cost
        
    
    # --- Public Getter for Derived state ---
    @property
    def need_escort(self):
        """This function returns the boolean for if the escort is needed
        Read-only access to a private status."""
        return self.__need_escort

    # --- Private method internal logic for Encapsulation ---
     
    def _update_escort_status(self):
        """
        Internal Method(signaled by the underscore) 
        to raise an alarm if the security level is high
        This Logic is hidden from the external user.
        """
        # Internal logic for determining if an escort is needed
        if self.__security_level >= 4:
            self.__need_escort = True
            print(f"HIGH ALERT: {self.__name} needs an escort.")
        else:
            self.__need_escort = False

    # ___ Private Method for External Action ___
    def log_incident(self):
        """A Method that perfoms actions related to the profile"""
        print(f"Incident logged for {self.__name}."
              f"Current security level: {self.__security_level}")

    
    def to_dict(self):
        """Converts the list to dictionaries"""
        return {
            'name': self.__name, 
            'cost': self.__estimated_cost, 
            'time': self.__time, 
            'security level': self.__security_level
        }
    


    def __str__(self):
        return f"{self.__name} at {self.__time} | Security: {self.__security_level} | Cost: {self.estimated_cost}"
    
    def __repr__(self):
        return self.__str__()
   
# --- Instantiating objects ---
client_a = Activity("Max", "2pm", 3, 5000)

# Controlled reading (Using the @property getter)
print("-" * 30)
print(f"Client Risk Level: {client_a.security_level}")
print(f"Escort status: {client_a.need_escort}")

# Controlled writing(Using the @Security_level.setter)
print("-" * 30)
client_a.security_level = 5 # This calls the setter method with validation

print(f"Armed Escort status: {client_a.need_escort}")
# Attempting to violate Encapsulation (prevents invalid data)
try:
    # Attemt\pting to set an invalid risk score 
    client_a.security_level = 100
except ValueError as e:
    print(f"Failed to set security level {e}.")

# Attempting to bypass the Getter/Setter interface
print("-" * 30)
try:
    # Attempting direct access to the mangled private variable
    client_a.__security_level = 1
    print("Direct assignment successful(but only created a new public attribute, not changing the original)")
except AttributeError:
       # This usually succeds in python, but it creates a 'new' attribute
    # named '__risk_rating' on the instance, leavind the original internal
    # variable(which is named "_ExecutiveProfile__risk_rating") unchanged
    pass
# The Original internal value remains protected and corrrect 
print(f"FInal Protected security Level(Read via getter): {client_a.security_level}")


class ItineraryManager:
    """
    This class will manage the collection 
    of activity objects and provide reporting/analysis.
    """
    def __init__(self, executive_name):
        self.__executive_name = executive_name
        self.__activities = [] # Empty list to add the activities
    
    @property
    def executive_name(self):
        """
        Returns the name of the executive/client for tis itinerary
        """
        return self.__executive_name
    
    def add_activity(self, activity_object):
        """
        Adds a new activity to the list 
        """
        if not isinstance(activity_object, Activity):
            print(f"Error: Object is not an Activity type: {type(activity_object)}")
            return
        if activity_object in self.__activities:
            print(f"{activity_object.name} is already in the list.")
        else:
            self.__activities.append(activity_object)
            print(f"{activity_object.name} has been added to the list.")

    def calculate_total_cost(self):
        """
        Calculates the total cost of the activity 
        Iterating through the list and sum of the 
        estimated cost (accessed via @property Getter).
        """
        # M1: Iteration(for loops) and calculation
        total = 0
        for activity in self.__activities:
            # Accessing estimated_cost via the @property
            total += activity.estimated_cost
        return round(total, 2) 
        
    def generate_security_report(self):
        # Iterations(for loops) and calculations
        print("\n---HIGH SECURITY REPORT---")
        found_high_risk = False
        for activity in self.__activities:
            # Accessing the security level via the @property
            if activity.security_level >= 4:
                print(f"Activity: {activity.name} | Security level: {activity.security_level} | Estimated Cost: {activity.estimated_cost}|"
                  f"Escort needed: {activity.need_escort}")
                found_high_risk = True     
        if not found_high_risk:
            print("No highrisk activity detected")
            print("-" * 30)

    def get_activity_details(self):
        """
        Returns the internal activities of the list.
        """
        return self.__activities
    
    def save_to_json(self, itinerary_data_json):
        """
        Converts the list of activity object to a list of dictionaries
        """
        # Serialization (M2/M3: Convert custom objects to list of dicts)
        new_master_list = [activity.to_dict() for activity in self.__activities]
            # File Handlinng and Dumping (M1/M4: Use try and except for safety)
        try:
            # Use 'w' mode (write) and a context manager for safety
            with open(itinerary_data_json, 'w', encoding= 'utf-8') as file_object:
                # Use json.dump() to write the ENTIRE list to the file object.
                # The indent = 4 is optional, but makes the output humanly readable 
                json.dump(new_master_list, file_object, indent = 4)
                print(f"\nItinerary safely logged to {itinerary_data_json}")
                # M1: Basic Exception Handling (M4) to catch file or JSON errors
        except Exception as e:
                # Catches unexpected errors (e.g., if the file path is invalid)
                print(f"\nFailed to save itinerary: {e}, file = sys.stderr")
    
    @classmethod
    def load_from_json(cls, itinerary_data_json):
        """
        Loads data from a JSON file and reconstitutes the Activity objects.
        Handles FileNotFoundError.
        """
        # M1: Try/Except BLock for safe file access
        try:
            # 'r' mode (read)
            with open(itinerary_data_json, 'r', encoding= 'utf-8') as file_object:
                # json.load() converts the JSON array back into a Python list of dictionaries(M2)
                data = json.load(file_object)
        except FileNotFoundError:
            print(f"[ERROR] The file '{itinerary_data_json}' was not found."
                f"Starting with an empty itinerary", file = sys.stderr)
            # Cannot determine the executive name from the file, return a default
            return cls("Default Executive")
        except json.JSONDecodeError:
            print(f"[ERROR] JSON Decode Error: The file contains invalid data", file=sys.stderr)
            return None # Indicate a fatal error 
        except Exception as e:
            print(f"[ERROR] An unexpected error occured during loading: {e}", file=sys.stderr) 
            return None
        
        if not data:
            print(f"[INFO] File '{itinerary_data_json}' loaded but was empty")
            return cls("Default Executive") # OR based on the hypothetical name of the data
        
        # Assuming the first actiivity's name might be used for the manager's name
        executive_name = data[0].get('name', 'client Alpha') # Default if name is missing
        # create new manager instance
        manager = cls(executive_name)
      
        # Deserialization: Convert dicts back to Activity objects     
        for item in data:
            try:
                # Crucially we create a new Activity object using the dictionary values
                # This automatically runs the @property setters, reusing our validation logic
                new_activity = Activity(
                 name = item['name'],
                 time = item['time'],
                 # Use a temporary value for initialisation
                 security_level = 1,
                 estimated_cost = 100
                )
                # Use get() to prevent keyerror if the key are missing from the JSON data
                security = item.get('security_level', 1)
                cost = item.get('estimated_cost', 0) 
                # We use the setters to ensure validation is performd
                new_activity.security_level = security
                new_activity.estimated_cost = cost
                # Add the validated and reconstructed activity object to manager 
                manager.add_activity(new_activity)
            except ValueCustomError as e:
                # Handle activities with missing required keys 
                print(f"[ERROR] Skipped activity '{item.get('name','Unknown')}' due to invalid data: {e}", file=sys.stderr)
            except KeyError as e:
                # Handles activities with missing keys
                print(f"[ERROR] Skipped activity with missing key; {e}", file=sys.stderr)
            except Exception as e:
                # Catch other potential os errors
                print(f"[ERROR] Unexpected error during activity creation: {e}", file=sys.stderr)
        print(f"[INFO] Successfully loaded and verified {len(manager.__activities)} activities.")
        return manager

def run_simulation():
    """Simulates a realistic situation of the snippet"""
    print("\n---- REPORT SETUP---")
    client_1 = Activity(name="Visit Market",time= "14:00",security_level= 2,estimated_cost= 1500.00)
    client_2 = Activity(name="Night Travel", time="22:00", security_level=4, estimated_cost=8000.00)
    client_3 = Activity(name="Border crossing", time="9:00", security_level=5,estimated_cost= 12000.00)
    client_4 = Activity(name="Musuem Tour", time="11:00", security_level=1, estimated_cost=2500)

    print("\n---- SESSION START----")

    # COntrolled writing (Using the @security_level.setter method)
    try:
        print("\n[COntrolled Writing - Setter Validation]")
        # Attempt to set an invalid risk score(should fail due to ValueCustomError)
        client_2.security_level = 100
    except ValueCustomError as e:
        print(f"Exception caught successfully: {e}")
    
    # Attempting to bypass the Setter/Getter Interface 
    try:
        print("\n[Attempting to Bypass Encapsulation (Name Mangling)]")
        # direct assignment to the mangle private variable 
        # This usally succeeds in python but creates a *new attribute*
        # named '_risk_rating' on the instance leaving the original internal
        # Variable (which is named'_Activity__security_level') unchanged
        client_4._Activity__security_level = 100
        print(f"Warning: The internal value remains protected and correct:"
              f"{client_4.security_level}")
    except AttributeError as e:
        print(f" Unexpected error: {e}")
        
    # 2. Setup ItineraryManager(Ëxecutive Client Alpha)
    manager1 = ItineraryManager("Executive Client Alpha")

    print("\n[Adding Activities to Itinerary Manager]")
    manager1.add_activity(client_1)
    manager1.add_activity(client_2)
    manager1.add_activity(client_3)
    manager1.add_activity(client_4)

    # Attempt to add an invalid object(should fail gracefully)
    manager1.add_activity("Not an Activity")
    
    # 3. Calculate Total cost and Generate Report 
    print(f"\nTotal Activity Loaded: [{len(manager1.get_activity_details())}]")
    print(f"TOTAL COST: ${manager1.calculate_total_cost():.2f}")
    manager1.generate_security_report()

    # 4. Save the Data(Serialization)
    itinerary_file_name = "itinerary_data.json"
    manager1.save_to_json(itinerary_file_name)
    
    # 5. Create new manager instance to simulate relaunch
    print("\n---SIMULATING APPLICATION RELOAD---")
    manager2 = ItineraryManager("Temporary Manager")
    print(f"Manager2 iscurrently empty: {len(manager2.get_activity_details())==0}")

    # 6. Load Data(Deserialization and Validation)
    manager3 = ItineraryManager.load_from_json(itinerary_file_name)
    
    if manager3:
        # 7. Verify the loaded Data
        print(f"\n[Verifying Loaded Data]")
        print(f"Total Activities Loaded: {len(manager3.get_activity_details())}")
        print(f"TOTAL COST: ${manager3.calculate_total_cost():.2f}")
        manager3.generate_security_report()
        
    # 8. Test File Not Found Error(cleanup for next run)
    if os.path.exists(itinerary_file_name):
        os.remove(itinerary_file_name)
        print(f"\n[CLEANUP] Deleted {itinerary_file_name}")
    
    # 9. Test file not found loading 
    print("\n[Testing File Not Found Error]")
    manager_test = ItineraryManager.load_from_json("non_existent_file.json")
    if manager_test:
        print(f"Test Manager created with executive: {manager_test.executive_name}")
    
    print("\n---SESSION END---")

if __name__ == "__main__":
    run_simulation()