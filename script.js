document.addEventListener('DOMContentLoaded', () => {
    const itemInput = document.getElementById('itemInput');
    const addButton = document.getElementById('addButton');
    const itemList = document.getElementById('itemList');

    // Function to add a new item
    function addItem() {
        const itemText = itemInput.value.trim();

        if (itemText !== '') {
            const listItem = document.createElement('li');
            listItem.textContent = itemText;

            // Create a remove button
            const removeButton = document.createElement('button');
            removeButton.textContent = 'Remove';
            removeButton.style.marginLeft = '10px'; // Add some space
            removeButton.style.backgroundColor = '#dc3545'; // Red color for remove
            removeButton.style.color = 'white';
            removeButton.style.border = 'none';
            removeButton.style.padding = '5px 10px';
            removeButton.style.borderRadius = '4px';
            removeButton.style.cursor = 'pointer';

            removeButton.onclick = function() {
                itemList.removeChild(listItem);
            };

            listItem.appendChild(removeButton);
            itemList.appendChild(listItem);
            itemInput.value = ''; // Clear the input field
        }
    }

    addButton.addEventListener('click', addItem);

    // Add item if Enter key is pressed in input field
    itemInput.addEventListener('keypress', function(event) {
        if (event.key === 'Enter') {
            addItem();
        }
    });
});
