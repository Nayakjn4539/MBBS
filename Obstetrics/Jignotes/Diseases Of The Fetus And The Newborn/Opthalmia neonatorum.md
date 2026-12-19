---
status: pending
tags: []
subject: Obstetrics
topic: Diseases Of The Fetus And The Newborn
up: 237
---

# Opthalmia neonatorum

### **[[Ophthalmia Neonatorum]]**

**Definition**
Ophthalmia neonatorum, also commonly referred to as neonatal conjunctivitis, is defined as the [[inflammation]] of the conjunctiva that occurs during the first month of life. 

**Mode of Transmission**
The condition is primarily acquired as an intranatal [[Hospital Infection Control\|infection]]. It occurs while the [[Human Chorionic Gonadotropin|fetus]] is passing through an infected birth passage during a vaginal delivery.

**Etiological Agents**
Although it can be caused by various microorganisms present in the maternal genital tract, the most significant and historically destructive pathogens responsible for this condition include:
*   *[[Neisseria gonorrhoeae]]* (responsible for gonococcal infection)
*   *[[Chlamydia trachomatis]]* (responsible for chlamydial infection)

*Mnemonic for Etiology*: **G**reat **C**are for the eyes. (**G**onococcus, **C**hlamydia).

**Clinical Significance**
The eyes are a common site for perinatal infection. While ophthalmia neonatorum may initially present as a trivial local infection, it has the potential to become a serious systemic illness or cause severe ocular morbidity (including blindness) if proper care and [[Mycobacterium Tuberculosis#Prophylaxis|prophylaxis]] are not initiated promptly.

**Prevention and Prophylaxis**
Proper prophylaxis is a mandatory standard in routine newborn care to prevent the incidence of this disease.

*   **Routine Eye Care**: Immediately after birth, the newborn's eyes should be kept clean using cotton wool soaked with sterile normal saline. This mechanical cleaning acts as a basic prophylaxis against ophthalmia neonatorum.
*   **Antimicrobial Prophylaxis**: Specific agents are utilized to prevent severe complications specifically from gonococcal infection and chlamydial infection. For instance, ophthalmic preparations like povidone-iodine drops have been shown in controlled trials to be highly effective as prophylaxis against the development of the condition. 

**Table: Summary of Ophthalmia Neonatorum**

| Feature | Description |
| :--- | :--- |
| **Onset Timeline** | Occurs during the first month of life |
| **Transmission Route** | Intranatal; acquired during passage through an infected birth canal |
| **Key Pathogens** | *Neisseria gonorrhoeae*, *Chlamydia trachomatis* |
| **Basic Prophylaxis** | Wiping the eyes with cotton wool and sterile normal saline |
| **Medical Prophylaxis** | Antimicrobial agents (e.g., povidone-iodine) administered shortly after birth |

> [!warning] Diagram Alert
> Flowchart illustrating the transmission of maternal cervical infection to the fetal eyes during vaginal delivery leading to ophthalmia neonatorum, followed by standard prophylactic steps

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
