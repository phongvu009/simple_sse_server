//Connect to SSE endpoint
const eventSource = new EventSource('/events');
const dataList = document.getElementById('data-list');

eventSource.onmessage = (event) => {
  try{
      console.log("Received event:", event.data);
      const newElement = document.createElement('li');
      newElement.textContent = `Message : ${event.data}`;
      dataList.appendChild(newElement);
      
  } catch (error) {
      console.log("Error is: ",error)
  }
}

eventSource.onerror = (error) => {
  console.error("EventSource error:",error);
  evetnSource.close();
}
