---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 596
---

# Cholera Enterocolitis

**Etiology and Classification**
*   **Causative Agent:** Cholera enterocolitis is an infectious disease of the gut caused by the bacterium **[[Vibrio cholerae]]**.
*   **Classification:** Pathologically, it is classified under bacterial enterocolitis, specifically driven by **enterotoxin-producing bacteria**. 
*   **Disease Category:** It is a classic prototype for **noninflammatory gastroenteritis**.

**Epidemiology**
*   While largely controlled or eliminated in the developed world, [[cholera]] continues to be a major public health problem and endemic infectious disease in **developing countries**.

> [!warning] Diagram Alert
> Flowchart depicting the ingestion of Vibrio cholerae, colonization of the intestinal mucosa, elaboration of enterotoxin, and the subsequent massive noninflammatory fluid secretion

**Pathogenesis**
*   **Toxin-Mediated Damage:** The primary pathogenic mechanism involves the elaboration of a potent [[Clostridium Perfringens#Enterotoxin|enterotoxin]] by the bacteria within the intestinal lumen. 
*   **Absence of Mucosal Invasion:** Because the bacteria produce an enterotoxin that alters physiological fluid secretion rather than directly invading, ulcerating, or destroying the intestinal mucosa, the resulting condition is strictly a **noninflammatory gastroenteritis**.
*   This lack of tissue destruction and inflammation sharply differentiates it from inflammatory or invasive diarrheas (such as those caused by *Shigella*, *Salmonella*, or *Campylobacter*).

**Clinical and Macroscopic Features**
*   **Stool Characteristics:** The hallmark clinical and macroscopic feature of cholera is the passage of voluminous, watery diarrhea. On visual inspection of the feces, it characteristically appears as opaque, whitish fluid known as **"rice water stools"**.
*   **Absence of Inflammatory Exudate:** Unlike inflammatory conditions (e.g., bacillary dysentery or [[inflammatory bowel disease]]), the stool in cholera will be remarkably free of gross blood, mucus, and pus cells.

**Summary Table: Key Clinicopathologic Features of Cholera Enterocolitis**

| Feature | Description |
| :--- | :--- |
| **Causative Organism** | Vibrio cholerae |
| **Pathogenic Mechanism** | Enterotoxin production |
| **Type of Gastroenteritis**| Noninflammatory gastroenteritis |
| **Classic Stool Appearance** | Rice water stools |
| **Global Burden** | Major health problem in developing countries |

**Mnemonic for Noninflammatory Gastroenteritis Organisms**
To remember the common agents causing noninflammatory, watery diarrhea, remember **"V-E-R-Y Watery"**:
*   **V** - *Vibrio cholerae*
*   **E** - *Enterotoxigenic Escherichia coli*
*   **R** - [[Acute Diarrhoeal Diseases|Rotavirus]] (Another common cause of watery diarrhea)
*   **Y** - Yellowish/white stools (like rice water stools) lacking blood or pus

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
