---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 350
---

# Enlist four potentially harmful practices in the community

### **Potentially Harmful Practices Endangering Infant Life**

In many communities, deep-rooted cultural beliefs and traditional practices significantly contribute to infant morbidity and a high Infant Mortality Rate (IMR). The following are four brutal and potentially harmful practices that endanger the life of infants:

**1. <u>Discarding Colostrum and Delaying Breastfeeding</u>**
*   **The Practice:** In some cultures, there is a widespread belief that the child should not be breastfed for the first three days of life, and the highly nutritious first milk (*colostrum*) is actively discarded. 
*   **The Danger:** Depriving the baby of colostrum removes a critical source of maternal antibodies, increasing the infant's susceptibility to severe infections, malnutrition, and neonatal mortality.

**2. <u>Application of Cow Dung to the Umbilical Cord</u>**
*   **The Practice:** Applying cow dung, mud, or unsterile ashes to the cut end of the umbilical cord stump.
*   **The Danger:** This highly unhygienic practice introduces *Clostridium tetani* spores and other lethal pathogens directly into the bloodstream, making it a leading cause of highly fatal **neonatal tetanus** and severe neonatal sepsis.

**3. <u>Withholding Fluids During Diarrhea</u>**
*   **The Practice:** The misconception that no liquids (including breast milk, water, or ORS) should be given to an infant suffering from diarrhea to "rest the gut" or stop the loose stools.
*   **The Danger:** This practice rapidly accelerates severe dehydration, electrolyte imbalance, hypovolemic shock, and death in an otherwise easily manageable childhood illness.

**4. <u>Use of Drastic Purgatives, Opium, or Skin Branding</u>**
*   **The Practice:** Administration of opium to sedate crying infants, giving drastic purgatives to "cleanse" the bowel, or branding the infant's skin with hot objects to ward off illnesses or the "evil eye". 
*   **The Danger:** These brutal habits cause physical trauma, severe third-degree burns, systemic toxicity, respiratory depression (from opium), and lethal secondary infections. 

*(Note: Other prevalent harmful practices include refusing immunization out of fear of fever, hiding eruptive fevers like measles to appease a Goddess instead of seeking medical care, and avoiding regular weighing out of fear of the "evil eye").*

---

### **Mnemonic** 

To easily remember these harmful community practices in exams, remember that bad practices cut the **CORD** of a healthy life:

*   **C** – **C**olostrum discarded (Delayed breastfeeding)
*   **O** – **O**pium, purgatives, and branding used on babies
*   **R** – **R**estricting fluids during diarrhea
*   **D** – **D**ung applied to the umbilical cord stump

---

### **Clinical Relevance**

Identifying these social pathologies is vital for a medical officer or community health worker. When evaluating a sick infant, **always take a detailed socio-cultural history**. For instance, an infant presenting with trismus and spasms on the 8th day of life (*neonatal tetanus*) should immediately prompt an investigation into local cord care practices and enforcement of the "5 Cleans" of delivery. Eradicating these practices requires *Health Education and Behavioral Change Communication (BCC)* rather than just symptomatic medical treatment. 

> [!warning] Diagram Alert
> A flowchart showing the sequence of a harmful cultural practice (e.g., cow dung on cord) leading to a pathological mechanism (tetanus spores entry/toxin release) and culminating in the ultimate clinical outcome (Neonatal Tetanus mortality).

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
