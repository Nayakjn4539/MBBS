---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 427
---

# Enlist 4 potentially harmful practices in the community

### <u>**Potentially Harmful Cultural Practices Endangering Infants**</u>

Certain age-old customs, beliefs, and brutal habits in the community greatly influence the infant mortality rate (IMR). Four major potentially harmful practices include:

**1. Application of Cow-Dung to the Umbilical Cord**
*   **The Practice:** In many rural communities, cow-dung is applied to the cut end of the umbilical cord as a traditional dressing. 
*   **The Danger:** This exposes the raw umbilical stump directly to *Clostridium tetani* spores, making it a leading cause of lethal **Neonatal Tetanus** (8th-day disease).

**2. Branding of the Skin and Administration of Opium/Purgatives**
*   **The Practice:** Infants are often subjected to skin branding with hot objects to "cure" ailments or ward off evil spirits. Additionally, traditional healers may administer opium to soothe a crying baby or give drastic purgatives.
*   **The Danger:** Branding leads to severe physical trauma and secondary bacterial infections (sepsis). Opium administration causes fatal respiratory depression and toxicity. 

**3. Colostrum Deprivation and Delayed Breastfeeding**
*   **The Practice:** A widespread belief exists that colostrum (the first breast milk) is heavy, indigestible, or "impure." Consequently, the colostrum is discarded, and breastfeeding is withheld for the first three days of life.
*   **The Danger:** Depriving the baby of colostrum severely compromises their immunity, as it is rich in anti-infective factors (like Secretory IgA, macrophages, and lactoferrin). It also paves the way for the introduction of contaminated pre-lacteal feeds (like honey or sugar water), triggering enteric infections.

**4. Withholding Liquids During Diarrhea**
*   **The Practice:** A dangerously misguided belief dictates that no liquids should be given to an infant suffering from diarrhea, under the assumption that it will "rest the gut" and stop the loose stools.
*   **The Danger:** This directly leads to rapid and severe dehydration, electrolyte imbalances, shock, and ultimately death. 

---

### <u>**Mnemonic to Remember**</u>
To easily recall these brutal infant care practices, remember the funny and simple acronym **"ABCD"**:
*   **A** – **A**pplying cow-dung to the cord
*   **B** – **B**randing the skin (and giving opium)
*   **C** – **C**olostrum discarded
*   **D** – **D**epriving liquids during diarrhea

---

### <u>**Clinical Relevance in Public Health**</u>
*   **Health Education:** As a medical officer, health education should focus specifically on eradicating *harmful* practices while leaving harmless customs (like applying a black dot/kajal to ward off the evil eye) alone unless they directly transmit infections like trachoma. 
*   **Training of Dais:** The untrained indigenous *dai* (Traditional Birth Attendant) is often responsible for promoting these unhygienic practices. Ensuring clean delivery requires rigorous training in the **"5 Cleans"** (Clean hands, Clean surface, Clean cord cut, Clean cord tie, Clean cord stump—no applicant) to eliminate neonatal tetanus.
*   **Baby Friendly Hospital Initiative (BFHI):** Modern maternal and child health interventions actively promote early initiation of breastfeeding (within half an hour of birth) and exclusive breastfeeding to combat the dangerous custom of discarding colostrum.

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
