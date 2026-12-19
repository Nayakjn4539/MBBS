---
status: pending
tags: []
subject: Community medicine
topic: Communication And Health Education
up: 608
---

# Enlist the differences between Health education and Propaganda

### **Differences Between Health Education and Propaganda**

Health education is a constructive process aimed at facilitating learning, whereas propaganda is intended to spread a particular systematized doctrine or brainwash an audience. The core differences as laid out by the Central Health Education Bureau are detailed below:

| **Characteristic** | **Health Education** | **Propaganda (Publicity)** |
| :--- | :--- | :--- |
| **Knowledge & Skills** | *Actively acquired* by the individual. | *Instilled or forced* into the minds of people. |
| **Thought Process** | Makes people think for themselves (Present). | Prevents or discourages thinking via ready-made slogans (Absent). |
| **Primitive Desires** | **Disciplines** and controls primitive desires. | **Arouses** and stimulates primitive desires. |
| **Behaviour Developed** | <ins>Reflective behaviour</ins> (trains people to use judgement before acting). | <ins>Reflexive behaviour</ins> (aims at impulsive actions). |
| **Appeals To** | **Reason** and intellect. | **Emotion** and sentiments. |
| **Develops** | Individuality, personality, and self-expression. | A standard, moulded pattern of attitudes and behaviours. |
| **Method of Acquisition** | Knowledge is acquired through **self-reliant activity**. | Knowledge is **spoon-fed** and passively received. |
| **Core Process** | **Behaviour-centred** (designed to change attitude and behaviour). | **Information-centred** (no active change of attitude designed). |

***

### **Mnemonic to Remember the Points of Difference**

**"<u>K</u>ids <u>T</u>hink <u>P</u>laying <u>B</u>rings <u>A</u>ll <u>D</u>ogs <u>A</u>nd <u>P</u>uppies"**

1. **<u>K</u>**nowledge & Skills
2. **<u>T</u>**hought process
3. **<u>P</u>**rimitive desires
4. **<u>B</u>**ehaviour developed
5. **<u>A</u>**ppeals to
6. **<u>D</u>**evelops (Individuality vs. Standard pattern)
7. **<u>A</u>**cquisition method
8. **<u>P</u>**rocess focus

***

### **Clinical & Public Health Relevance**

*   **Long-term Behavioral Change:** When addressing public health challenges like tobacco cessation, family planning, or chronic disease prevention, mere *propaganda* (e.g., just broadcasting messages on the radio or putting up billboards) is usually inadequate. Information alone does not change a person's lifestyle.
*   **The Socratic Approach:** True *health education* utilizes two-way (*Socratic*) communication methods such as Focus Group Discussions (FGDs) or one-on-one counseling using the **GATHER** approach. This ensures the community is actively participating, voicing their doubts, and making an *informed, voluntary* decision to change their behavior.
*   **The Bridge to Services:** Health education acts as the critical bridge connecting the community needing healthcare with the institutions providing it. It converts "unfelt needs" into "felt needs," ensuring that people actively seek out resources like immunization clinics or DOTS centers.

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
