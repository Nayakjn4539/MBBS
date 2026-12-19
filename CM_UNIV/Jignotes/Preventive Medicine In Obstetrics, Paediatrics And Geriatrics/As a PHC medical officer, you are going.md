---
status: Exam2
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 305
---

# As a PHC medical officer, you are going

### **A) Communication Process for Breastfeeding Awareness**

Communication is a two-way process of exchanging ideas, feelings, and information. When a PHC Medical Officer goes to the field to educate postnatal mothers about breastfeeding, the communication process unfolds through five essential components:

> [!warning] Diagram Alert
> Flowchart of the communication process showing Sender (PHC Medical Officer) -> Message (Breastfeeding awareness) -> Channel (Face-to-face/AV aids) -> Receiver (Postnatal Mothers) -> Feedback (Questions/Return demonstration) returning to Sender 

**1. Sender (Communicator)**
*   **Role:** You, the PHC Medical Officer, are the originator of the message. 
*   **Requirements:** To be effective, you must clearly define your objectives, understand your audience (postnatal mothers), and know the message and channels thoroughly. Your impact relies on your social status, knowledge, and prestige in the community.

**2. Message (Content)**
*   **Role:** The specific information you transmit for the mothers to receive, understand, accept, and act upon. 
*   **Requirements:** In this scenario, the message includes the importance of colostrum, exclusive breastfeeding for 6 months, proper latching techniques, and feeding on demand. The message must be clear, meaningful, culturally appropriate, and based on the mothers' *felt needs*.

**3. Channel (Medium)**
*   **Role:** The physical bridges or media used to communicate the message.
*   **Requirements:** For postnatal mothers in the field, **interpersonal (face-to-face) communication** is the most persuasive and effective channel. You can supplement this with visual aids (flip charts, posters) or *demonstrations* (e.g., demonstrating proper positioning and attachment using a doll).

**4. Receiver (Audience)**
*   **Role:** The postnatal mothers. 
*   **Requirements:** Communication is meaningless without an audience. The mothers' frame of mind, existing opinions, prejudices, and cultural beliefs regarding infant feeding (e.g., prelacteal feeds like honey or sugar water) will dictate how they interpret your message.

**5. Feedback (Effect)**
*   **Role:** The flow of information back from the mothers to you.
*   **Requirements:** It is the reaction of the audience. If the message is not clear, mothers might reject it. Feedback allows you to modify your message to make it acceptable. For example, asking the mothers to return-demonstrate the breastfeeding attachment or asking them questions to verify their understanding.

---

### **B) Barriers of Communication**

Health education often fails due to communication barriers between the educator and the community. 

**Mnemonic to remember barriers:** **"<u>C</u>razy <u>P</u>hysicians <u>E</u>at <u>P</u>lum <u>T</u>arts"** 
*(**C**ultural, **P**hysiological, **E**nvironmental, **P**sychological, **T**echnical)*

| Type of Barrier | Description and Examples |
| :--- | :--- |
| **<u>C</u>ultural** | Stems from differences in background. Includes illiteracy, varying levels of knowledge, deeply rooted customs, beliefs, religion, economic/social class differences, and language variations. *Example: Mothers believing colostrum should be discarded or that prelacteal feeds are necessary.* |
| **<u>P</u>hysiological** | Physical limitations in the sender or receiver. Includes difficulties in hearing or expression. |
| **<u>E</u>nvironmental** | External distractions during the health education session. Includes loud noise, invisibility (poor lighting), or congestion/overcrowding. |
| **<u>P</u>sychological** | Mental or emotional hurdles. Includes emotional disturbances, neurosis, varying levels of intelligence, and comprehension difficulties. *Example: A mother suffering from postpartum blues or anxiety might not register the breastfeeding advice.* |
| **<u>T</u>echnical** | Flaws in the delivery method. Includes inappropriate selection of media, inadequate projection of audio-visual aids, or concealment of information. |

***Clinical Relevance in Community Medicine:*** 
*When counselling a postnatal mother, the physician must communicate on three planes: **Emotional** (sympathetic listening to establish rapport), **Cultural** (couching scientific advice in terms that fit existing cultural patterns without openly challenging them), and **Intellectual** (reducing social distance by avoiding heavy medical jargon). For example, explaining "demand feeding" using simple, relatable local dialects ensures the message bypasses cultural and psychological barriers.*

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
