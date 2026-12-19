---
status: pending
tags: []
subject: Community medicine - kpark
topic: Health Care Of The Community
up: 186.2
---

# Principles of Health education

### **<u>Principles of Health Education</u>**

Health education brings together the art and science of medicine and the principles of general education. The 12 core principles form the psychological and sociological foundation for effectively changing health behaviors in any community.

**Mnemonic to remember the 12 Principles:**
***"Crazy Patients Make Clinics Interesting, Really Liking Knowledgeable Students Giving Free Lozenges!"***
*   **C**razy $\rightarrow$ **C**redibility
*   **P**atients $\rightarrow$ **P**articipation
*   **M**ake $\rightarrow$ **M**otivation
*   **C**linics $\rightarrow$ **C**omprehension
*   **I**nteresting $\rightarrow$ **I**nterest
*   **R**eally $\rightarrow$ **R**einforcement
*   **L**iking $\rightarrow$ **L**earning by doing
*   **K**nowledgeable $\rightarrow$ **K**nown to unknown
*   **S**tudents $\rightarrow$ **S**etting an example
*   **G**iving $\rightarrow$ **G**ood human relations
*   **F**ree $\rightarrow$ **F**eedback
*   **L**ozenges $\rightarrow$ **L**eaders

---

#### **1. <u>Credibility</u>**
*   It is the degree to which the message is perceived as **trustworthy** by the receiver.
*   Good health education must be consistent with scientific knowledge, the local culture, the educational system, and social goals.

#### **2. <u>Participation</u>**
*   Participation is a **key word** in health education based on the psychological principle of active learning.
*   People should actively work with health workers to identify their own health problems and develop practical solutions. 

#### **3. <u>Motivation</u>**
*   Defined as awakening the fundamental desire to learn.
*   Involves two types of motives:
    *   *Primary motives:* Inborn driving forces initiating action (e.g., survival, hunger).
    *   *Secondary motives:* Based on desires created by outside incentives (e.g., praise, reward, recognition, and rivalry).

#### **4. <u>Comprehension</u>**
*   The educator must know the level of understanding, education, and literacy of the target audience.
*   Always communicate in the **language the people understand** and avoid complex medical jargon that acts as a barrier.

#### **5. <u>Interest</u>**
*   People are unlikely to listen to things that do not interest them.
*   Health teaching should always relate to the **"felt-needs"** of the people (the health needs the community recognizes themselves). 

#### **6. <u>Reinforcement</u>**
*   Since individuals may forget information over time, repetition at regular intervals is necessary to ensure the message is internalized and acted upon.

#### **7. <u>Learning by Doing</u>**
*   Learning is most effective when accompanied by active practice and demonstration.
*   This is beautifully expressed in the Chinese aphorism: *"If I hear it I forget it; If I see it I remember it; If I do it I know it"*.

#### **8. <u>Known to Unknown</u>**
*   Teaching must proceed systematically from **concrete to abstract**, from **simple to complicated**, and from **easy to difficult**.
*   Start with what the people already understand (the known) and use it as a peg to hang new knowledge (the unknown).

#### **9. <u>Setting an Example</u>**
*   The health educator must **practice what they preach**.
*   *Example:* A health educator's teaching on the hazards of smoking will sound completely hollow if they smoke during the lecture.

#### **10. <u>Good Human Relations</u>**
*   The educator must be **friendly, sympathetic, and respectful** towards the community's problems, no matter how peculiar they may seem.
*   Building good relationships goes hand in hand with developing effective communication skills.

#### **11. <u>Feedback</u>**
*   Feedback is a key concept of the systems approach.
*   It allows the health educator to evaluate the audience's understanding and modify the elements of the message or channel to ensure successful communication.

#### **12. <u>Leaders</u>**
*   People learn best from individuals they respect and regard highly.
*   Local leaders (village headman, school teacher, or political worker) act as **agents of change** and should be utilized to penetrate the community successfully.

---

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step application of the 12 Principles of Health Education in a community setting, starting from identifying local Leaders and Felt-needs (Interest) to continuous Feedback and Reinforcement

### **<u>Summary Table of Principles</u>**

| Principle | Core Concept | Practical Application |
| :--- | :--- | :--- |
| **Credibility** | Trustworthiness | Base facts on accurate science & respect local culture. |
| **Participation** | Active involvement | Encourage the community to solve their own problems. |
| **Motivation** | Desire to learn | Use incentives and praise to encourage healthy behavior. |
| **Comprehension** | Plain language | Avoid medical jargon; speak the local dialect. |
| **Interest** | Felt-needs | Address what the people actually want to learn about. |
| **Reinforcement** | Repetition | Repeat key messages consistently to ensure retention. |
| **Learning by doing** | Practical training | Teach skills via demonstrations (e.g., ORS preparation). |
| **Known to unknown** | Step-wise learning | Link new health facts to existing community knowledge. |
| **Setting an example** | Role modeling | Practice healthy habits yourself before teaching others. |
| **Good relations** | Sympathy & Friendship| Build strong rapport and trust with clients. |
| **Feedback** | Two-way communication | Adjust your message based on the audience's response. |
| **Leaders** | Agents of change | Use respected local figures to advocate for your program. |

---

### **<u>Clinical Relevance</u>**
When managing a newly diagnosed hypertensive or diabetic patient in a primary health center, merely handing them a prescription is inadequate. A physician must apply these principles by first establishing **Good Human Relations** and ensuring the medical advice's **Credibility**. By assessing the patient's current dietary habits (**Known**), the doctor can smoothly introduce necessary dietary modifications (**Unknown**) in a **Comprehensible** local language. Motivating the patient by explaining the benefits of preventing complications (**Motivation**) and demonstrating how to prepare a proper diabetic diet or check blood sugar (**Learning by doing**) ensures long-term compliance. Finally, taking **Feedback** during follow-up visits allows the doctor to **Reinforce** the education.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
