const API_URL=" http://127.0.0.1:8000";
async function addStudent(){

    const name=document.getElementById("name").value;
    const age=document.getElementById("age").value;
    const course=document.getElementById("Course").value;
    
    await fetch(`${API_URL}/students`,
    {
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            name,
            age:Number(age),
            course
        })
    });

    loadStudent();
}

async function loadStudent(){
    
    const response=await fetch(`${API_URL}/students`);

    const students=await response.json();

    let output="";
    
    students.forEach(student=>{

   output+= `
   <li>
     ${student[1]} - ${student[2]} - ${student[3]}

   </li>
   `;
   
   });

   document.getElementById("studentList").innerHTML=output;     
    
}
loadStudents();