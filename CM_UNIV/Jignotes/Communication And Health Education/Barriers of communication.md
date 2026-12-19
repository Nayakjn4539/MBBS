---
status: pending
tags: []
subject: Community medicine
topic: Communication And Health Education
up: 603
---

# Barriers of communication

### **Barriers of Communication in Health Education**

Health education often fails due to communication barriers existing between the health educator (sender) and the community or patient (receiver). These barriers disrupt the flow of information, leading to misinterpretation and preventing the desired behavioral change. 

#### **Classification of Barriers**

**1. <u>Physiological Barriers</u>**
These refer to the physical and biological limitations of the sender or the receiver.
*   **Hearing difficulties:** Deafness, age-related hearing loss, or ear infections preventing the patient from hearing the advice.
*   **Difficulties in expression:** Speech disorders, vocal cord issues, or conditions like facial paralysis that hinder the educator's or patient's ability to speak clearly.

**2. <u>Psychological Barriers</u>**
These involve the mental and emotional state of the individuals involved, which can severely cloud judgment and listening skills.
*   **Emotional disturbances:** High anxiety, grief, fear, or anger (e.g., a patient who has just been diagnosed with cancer may be too emotionally distressed to process further information).
*   **Neurosis:** Psychological conditions affecting focus and reality perception.
*   **Level of intelligence:** Mental retardation or learning disabilities affecting the patient's capacity to grasp health concepts.
*   **Comprehension difficulties:** Inability to understand complex medical jargon.

**3. <u>Environmental Barriers</u>**
These are external, physical factors in the surroundings that block, distort, or distract from the message.
*   **Noise:** Background traffic, hospital alarms, or loud voices in a crowded OPD.
*   **Invisibility:** Poor lighting, physical obstructions, or inability to see visual aids like posters or flip charts.
*   **Congestion:** Overcrowded clinics leading to a lack of privacy, making patients uncomfortable to share personal history.

**4. <u>Cultural Barriers</u>**
These arise from differences in social norms, beliefs, and backgrounds between the health professional and the community.
*   **Illiteracy:** Inability to read written health education materials, pamphlets, or prescriptions.
*   **Language variations:** Differences in dialects, slang, or lack of a common spoken language.
*   **Customs, beliefs, and religion:** Traditional practices or taboos that directly contradict modern medical advice (e.g., vaccine hesitancy due to religious beliefs).
*   **Socio-economic differences:** The vast class divide between a highly educated urban doctor and an impoverished rural patient.
*   **Attitudes:** Deep-seated prejudices or mistrust against modern medicine or government health workers.

---

#### **Summary of Communication Barriers**

| Barrier Type | Key Examples |
| :--- | :--- |
| **Physiological** | Hearing loss, speech defects, vocal impairment |
| **Psychological** | Anxiety, fear, low IQ, emotional distress, medical jargon |
| **Environmental** | OPD noise, poor lighting, overcrowding, lack of privacy |
| **Cultural** | Language gap, illiteracy, religious taboos, poverty, folk beliefs |

---

#### **Mnemonic to Remember the Barriers**
*Mnemonic:* **<u>P</u>**lease **<u>P</u>**ass **<u>E</u>**xtra **<u>C</u>**hicken!
*   **P** = **P**hysiological
*   **P** = **P**sychological
*   **E** = **E**nvironmental
*   **C** = **C**ultural

---

#### **Clinical Relevance**
In clinical practice, overcoming these barriers is essential for ensuring patient compliance. For example, a young, urban-trained physician posted at a rural Primary Health Centre (PHC) will frequently encounter **cultural and language barriers**. Prescribing a medication with the instruction "take after dinner" might fail completely if the patient lives in extreme poverty and skips dinner (socio-economic barrier), or if they simply do not understand the doctor's dialect. A successful doctor must identify these roadblocks and bypass them by using local languages, visual aids, family involvement, and demonstrating a highly sympathetic attitude.

> [!warning] Diagram Alert
> Flowchart illustrating the communication process (Sender -> Message -> Channel -> Receiver) with a large "Barrier/Noise" block striking the pathway like a lightning bolt, disrupting the connection between the channel and the receiver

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
