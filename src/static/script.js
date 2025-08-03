const eventSource = new EventSource('/events');
//const eventSource = new EventSource('http://192.168.68.70:8082/events');
const toolList = document.getElementById('tool-list'); // Ensure this ID exists in index.html
const dataList = document.getElementById('data-list'); // Ensure this ID exists in index.html


// Handle tool availability updates
eventSource.addEventListener('tool_availability', (event) => {
  console.log("Received tool availability event:", event.data);
  const tools = JSON.parse(event.data); // Parse the JSON data

  // Clear previous list items
  if (toolList) { // Add a check to ensure toolList exists before manipulating
      toolList.innerHTML = '';
      // Go over each data point, do processing or rendering
      tools.forEach( tool => {
        const item = document.createElement('li');
        item.textContent = `${tool.name}: ${tool.description}`; // Corrected typo
        toolList.appendChild(item);
      });
  } else {
      console.error("Error: Element with ID 'tool-list' not found in the DOM.");
  }
});

eventSource.onmessage = (event) => {
  try {
      console.log("Received data event:", event.data); // Changed log message for clarity
      if (dataList) { // Add a check to ensure dataList exists
          const newElement = document.createElement('li');
          newElement.textContent = `Message : ${event.data}`;
          dataList.appendChild(newElement);
      } else {
          console.error("Error: Element with ID 'data-list' not found in the DOM.");
      }

  } catch (error) {
      console.error("Error parsing or processing data event:", error); // Changed log message
  }
};

eventSource.onerror = (error) => {
  console.error("EventSource error:", error);
  eventSource.close();
};

