---
status: pending
tags: []
subject: Pediatrics
topic: Otorhinolaryngology
up: 309
---

# Ankyloglossia

### **Ankyloglossia (Tongue Tie)**

**Definition and Etiology**
Ankyloglossia, commonly referred to as tongue tie, is a congenital developmental anomaly characterized by the limitation of anterior tongue mobility. This restriction is caused by a congenitally short, thick, or tight lingual frenulum. 

**Clinical Features**
*   **Restricted Mobility:** The infant or child exhibits an inability to normally protrude the tongue. A very short and tight lingual frenulum might completely restrict tongue protrusion beyond the margins of the lips.
*   **Morphological Changes:** Attempted protrusion of the tongue often leads to a characteristic clefting or notching of the tongue tip, giving it a heart-shaped appearance.
*   **Spectrum of Severity:** Mild forms of the condition are highly common and often asymptomatic.

> [!warning] Diagram Alert
> lateral and frontal view of the oral cavity showing a short, tethered lingual frenulum restricting anterior tongue movement and causing a notched/heart-shaped tongue tip upon protrusion

**Clinical Impact and Complications**
*   **Feeding Difficulties:** The restricted movement can significantly interfere with feeding. In neonates, it is a well-known cause of poor latching and ineffective suckling during breastfeeding.
*   **Speech Implications:** It is a common misconception that ankyloglossia causes a delay in the onset of speech. It does **NOT** result in speech delay. However, the mechanical restriction can negatively affect the *clarity* of speech and proper articulation of certain sounds.

**Management and Treatment**
*   **Conservative Management:** Mild forms of ankyloglossia typically do not affect speech or feeding and tend to improve spontaneously as the patient grows and the oral cavity expands. Observation and parental reassurance are sufficient for these cases.
*   **Surgical Intervention:** If the short lingual frenulum causes significant interference with feeding (e.g., failure to thrive, severe maternal nipple pain during breastfeeding) or impairs speech clarity, surgical correction is necessitated. Common surgical procedures include frenotomy (simple clipping) or frenuloplasty.

**Mnemonic to remember Ankyloglossia indications:**
Think **TIE**:
*   **T**ight lingual frenulum
*   **I**nterferes with feeding and speech clarity (but *not* speech delay)
*   **E**xcision (surgical correction) needed if symptomatic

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
