---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 897
---

# Waterhouse-Friderichsen Syndrome

### Definition
Waterhouse-Friderichsen syndrome is an uncommon but catastrophic and life-threatening medical emergency characterized by acute adrenocortical insufficiency resulting from massive bilateral adrenal hemorrhage. It is classically associated with an overwhelming [[Sepsis|septicemia]]. 

### Epidemiology
While the syndrome can affect individuals of any age group, it is most commonly observed in children. 

### Aetiology
The syndrome typically follows an overwhelming bacterial infection. The most famously associated organism is *[[Neisseria meningitidis]]*, but several other bacteria are known to trigger the syndrome:
*   *Neisseria meningitidis* (Classic cause)
*   *[[Pseudomonas Aeruginosa|Pseudomonas]]* species
*   Pneumococci (*Streptococcus pneumoniae*)
*   *[[Haemophilus influenzae]]*
*   *Staphylococci*

*Mnemonic for Causative Organisms:* **N**ever **P**ut **H**ealthy **S**tudents **P**ast **S**hock
*   **N**eisseria meningitidis
*   **P**seudomonas
*   **H**aemophilus influenzae
*   **S**treptococcus pneumoniae (Pneumococci)
*   **S**taphylococci

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis from severe bacterial infection and endotoxin release to disseminated intravascular coagulation, ultimately leading to bilateral adrenal hemorrhage and shock

### Pathogenesis
1. **Overwhelming Infection:** The patient develops severe bacterial sepsis due to one of the causative organisms.
2. **Coagulopathy:** The profound systemic inflammatory response triggers Disseminated Intravascular Coagulation (DIC).
3. **Microvascular Thrombosis & Bleeding:** Widespread microvascular thrombi formation and consumption of clotting factors lead to a severe bleeding diathesis, specifically manifesting as massive bilateral adrenal hemorrhage. 
4. **Gland Destruction:** The extensive bleeding rapidly destroys the [[adrenal cortex]], rendering the adrenal glands non-functional.
5. **Acute Crisis:** The sudden loss of adrenal steroids (glucocorticoids and mineralocorticoids) plunges the patient into rapidly progressing acute adrenocortical insufficiency.

### Clinical Features
The clinical presentation is dramatic and deteriorates very rapidly:
*   **Hypotension and [[Shock]]:** Rapidly progressing and profound shock that is often unresponsive to standard fluid resuscitation due to the sudden loss of adrenal vascular tone regulation.
*   **Cutaneous Manifestations:** Widespread [[Hemorrhagic Disorders|purpura]], petechiae, and large ecchymoses on the skin due to the underlying coagulopathy and vascular damage.
*   **Coagulopathy:** Clinical and laboratory evidence of Disseminated Intravascular Coagulation.
*   Overwhelming signs of severe sepsis and multiorgan failure.

### Morphological Findings

| Pathology | Characteristics |
| :--- | :--- |
| **Gross Appearance** | The [[Adrenal Glands - Anatomy and Physiology\|adrenal glands]] undergo massive bilateral adrenal hemorrhage. The glands are literally converted into **sacs of blood**. The normal yellow-orange adrenal cortex and grey [[adrenal medulla]] architecture are completely obliterated by the massive hematoma. |
| **Microscopic Appearance** | There is extensive extravasation of red blood cells destroying the parenchymal cells of the adrenal cortex. Variable amounts of necrotic tissue, fibrin thrombi in small vessels (consistent with DIC), and a sparse inflammatory infiltrate may be seen depending on the rapidity of the disease course. |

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
