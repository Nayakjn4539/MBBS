---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 660
---

# Chronic Cholecystitis

Chronic cholecystitis is the chronic inflammation of the gallbladder, typically arising as a consequence of long-standing chemical and mechanical irritation by gallstones. 

#### Etiology and Pathogenesis
*   **Primary Cause:** The condition is predominantly due to chemical irritation from longstanding [[cholelithiasis]] (gallstones).
*   **Relationship to Acute Attacks:** It can develop insidiously or follow superimposed bouts of [[acute cholecystitis]].
*   **Gallstone Types:** Chronic inflammation is invariably present in gallbladders containing mixed or combined gallstones.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of chronic cholecystitis, starting from cholelithiasis, leading to mucosal irritation, muscular hypertrophy, herniation of mucosa (Rokitansky-Aschoff sinuses), and eventual fibrosis/calcification

#### Clinical Features
Patients generally present with a history of recurrent, mild-to-moderate symptoms rather than an acute abdomen. 
*   **Pain:** Vague right upper quadrant pain or a constant dull ache in the right hypochondrium and epigastrium.
*   **Food association:** Pain is classically exacerbated after eating (postprandial pain).
*   **Dyspepsia:** Nausea and flatulence are highly common presentations.
*   **Colic:** Biliary colic may occasionally occur if a stone passes into the bile ducts.

> **Mnemonic for Chronic Cholecystitis Presentation:** **P-A-I-N**
> *   **P**ostprandial worsening (especially after fatty meals)
> *   **A**che in the right upper quadrant/epigastrium
> *   **I**ndigestion (Nausea and flatulence)
> *   **N**o systemic signs of severe acute infection (like high fever/leukocytosis) initially 

#### Morphologic Features

##### Gross Pathology
*   The gallbladder is often contracted and firm.
*   The gallbladder wall shows extensive [[fibrosis]] and thickening.

##### Microscopic Pathology
*   **Hallmark Lesion:** The pathognomonic feature is the presence of Rokitansky-Aschoff sinuses, which are characterized by the herniation of the gallbladder mucosa deep into the underlying muscular wall.
*   **Epithelial Changes:** The mucosa may undergo squamous metaplasia in response to chronic irritation by stones. 
*   **Inflammatory Infiltrate:** Chronic inflammatory cells (lymphocytes, plasma cells, and macrophages) are scattered throughout the fibrotic wall.

#### Complications

| Complication | Description & Significance |
| :--- | :--- |
| **Porcelain Gallbladder** | A late complication resulting in a shrunken, hard gallbladder due to extensive fibrosis and dystrophic calcification. |
| **Gallbladder Carcinoma** | Long-standing chronic cholecystitis and cholelithiasis carry an increased risk for gallbladder carcinoma (primarily [[adenocarcinoma]], but areas of squamous metaplasia can give rise to [[squamous cell carcinoma]]). |

#### Diagnosis and Management
*   **Imaging:** Cholecystography or routine abdominal ultrasonography usually allows radiologic visualization of the offending gallstones.
*   **Treatment:** The definitive treatment is a [[cholecystectomy]]. Surgical removal is strictly indicated, especially if a porcelain gallbladder is identified, due to the markedly increased risk for gallbladder carcinoma.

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
