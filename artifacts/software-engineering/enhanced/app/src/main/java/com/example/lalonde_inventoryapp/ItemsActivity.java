package com.example.lalonde_inventoryapp;

import android.content.Intent;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.GridLayout;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import java.util.ArrayList;

// Added imports required for inventory search
import android.widget.EditText;
import android.text.TextWatcher;
import android.text.Editable;
import java.util.Locale;

/**
 * This activity displays the list of inventory items in a grid layout.
 * This is the first screen users will see after a successful login.
 *
 * @author Carl LaLonde
 *
 * Original Creation Date: 2/23/2025
 * Enhanced for CS 499 Date 11/21/2026
 *
 * New funtionality:
 *  - Added real-time inventory searching.
 *  - Removed redundant inventory loading.
 */
public class ItemsActivity extends AppCompatActivity {

    private DatabaseHelper dbHelper;
    private GridLayout gridLayout;
    private ArrayList<Item> itemsList;
    private SharedPreferences sharedPreferences;
    private EditText searchInventory; //Search text to filter inventory items

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_items_screen);

        dbHelper = new DatabaseHelper(this);
        sharedPreferences = getSharedPreferences("LoginPrefs", MODE_PRIVATE);
        gridLayout = findViewById(R.id.gridlayout);
        itemsList = new ArrayList<>();
        //Connect new search field in activity_items_screen.xml to the java activity.
        searchInventory = findViewById(R.id.searchInventory);

        // Initialize buttons
        Button itemsButton = findViewById(R.id.itemsButton);
        Button addItemButton = findViewById(R.id.addItemButton);
        Button messagesButton = findViewById(R.id.messagesButton);
        Button logoutButton = findViewById(R.id.logoutButton);

        // Set up click listeners
        itemsButton.setOnClickListener(view -> openActivity(ItemsActivity.class));
        addItemButton.setOnClickListener(view -> openActivity(AddNewItemActivity.class));
        messagesButton.setOnClickListener(view -> openActivity(MessagesActivity.class));
        logoutButton.setOnClickListener(view -> logoutUser());

        searchInventory.addTextChangedListener(new TextWatcher() {

            @Override
            public void beforeTextChanged(CharSequence s, int start, int count, int after) {}

            @Override
            public void onTextChanged(CharSequence s, int start, int before, int count) {
                //Update inventory results as user types.
                filterInventory(s.toString());
            }
            @Override
            public void afterTextChanged(Editable s) {}

        });

        // Load and display inventory items
        //loadInventory();  Redundant as onResume() automatically calls upon start
    }

    // Opens the correct activity when a button is clicked.
    private void openActivity(Class<?> activityClass) {
        Intent intent = new Intent(ItemsActivity.this, activityClass);
        startActivity(intent);
    }

    // Logs out the user.
    private void logoutUser() {
        SharedPreferences.Editor editor = sharedPreferences.edit();
        editor.putBoolean("isLoggedIn", false);
        editor.apply();
        startActivity(new Intent(ItemsActivity.this, LoginActivity.class));
        finish();
    }

    // Load inventory items from the database and add them to a list.
    private void loadInventory() {
        itemsList.clear(); // Clear existing list to prevent duplication

        try (Cursor cursor = dbHelper.getInventoryItems()) {
            // Check if the cursor is valid.
            if (cursor == null) {
                Toast.makeText(this, "Unable to load inventory.", Toast.LENGTH_SHORT).show();

                populateGridLayout(new ArrayList<>());
                return;
            }

            // if no items are found
            if (cursor.getCount() == 0) {
                Toast.makeText(this, "No items found!", Toast.LENGTH_SHORT).show();
            }

            //Retrieve database column indexes before processing the inventory records.
            int idColumn = cursor.getColumnIndexOrThrow("item_id");
            int nameColumn = cursor.getColumnIndexOrThrow("name");
            int descriptionColumn = cursor.getColumnIndexOrThrow("description");
            int quantityColumn = cursor.getColumnIndexOrThrow("quantity");

            // Create item objects from teh database records.
            while (cursor.moveToNext()) {
                int itemId = cursor.getInt(idColumn);
                String itemName = cursor.getString(nameColumn);
                String itemDescription = cursor.getString(descriptionColumn);
                int itemQuantity = cursor.getInt(quantityColumn);

                itemsList.add(new Item(itemId, itemName, itemDescription, itemQuantity));

            }

        }

        //Apply current search after loading inventory.
        filterInventory(searchInventory.getText().toString());
    }

    //Searches the complete inventory list for item names contained in the entered text.
    private void filterInventory(String searchText) {
        ArrayList<Item> filteredItems = new ArrayList<>();

        //Remove extra whitespace and convert to lowercase.
        String searchQuery = searchText.trim().toLowerCase(Locale.ROOT);

        //Search through inventory list
        for (Item item : itemsList) {
            String itemName = item.getName();

            //compare item names
            if (itemName != null && itemName.toLowerCase(Locale.ROOT).contains(searchQuery)) {
                filteredItems.add(item);
            }
        }

        //Display matching inventory items.
        populateGridLayout(filteredItems);
    }

    //Allows the same method to display all inventory items or filtered items.
    private void populateGridLayout(ArrayList<Item> displayItems) {
        //Clear grid before repopulating.
        gridLayout.removeAllViews();

        //Iterate through the supplied list
        for (Item item : displayItems) {
            View itemView = getLayoutInflater().inflate(R.layout.grid_item, gridLayout, false);

            //Set item name and quantity.
            TextView itemName = itemView.findViewById(R.id.itemName);
            TextView itemQuantity = itemView.findViewById(R.id.itemQuantity);
            itemName.setText(item.getName());
            itemQuantity.setText("Qty: " + item.getQuantity());

            //Open ItemDetailsActivity when an item is selected.
            itemView.setOnClickListener(view -> {
                Intent intent = new Intent(ItemsActivity.this, ItemDetailsActivity.class);
                intent.putExtra("itemId", item.getId());
                intent.putExtra("itemName", item.getName());
                intent.putExtra("itemDescription", item.getDescription());
                intent.putExtra("itemQuantity", item.getQuantity());

                startActivity(intent);
            });

            gridLayout.addView(itemView);
        }
    }

    //Reloads inventory when returning to the screen.
    @Override
    protected void onResume() {
        super.onResume();
        loadInventory(); // Refresh inventory when user returns
    }
}