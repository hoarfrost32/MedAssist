const sendBtn = document.querySelector('#send-button')
const ans = document.querySelector('#ans')
const newBtn = document.querySelector('#new-button')

sendQ = function() {
    q_inp = document.getElementById('input').value 
    ans.innerText = 'Loading....'
    fetch('http://localhost:5000/query', {
        method: "POST",
		headers: {
			'Accept': 'application/json',
			'Content-Type': 'application/json'
		  },
        body: JSON.stringify({
          q: q_inp
        })})
      .then(res => res.json())
      .then(data => {
        ans.innerText = data['ans']
      })
      .catch(error => console.log(error))
}

newQ = function() {
    
    try {
        document.getElementById('input').value = ''
        ans.innerText = ''
    }
    catch(err) {
        console.log(err)
    } 
}

sendBtn.addEventListener('click', sendQ)
newBtn.addEventListener('click', newQ)