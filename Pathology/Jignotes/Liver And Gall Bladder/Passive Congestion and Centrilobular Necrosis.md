---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 651
---

# Passive Congestion and Centrilobular Necrosis

### Definition and Overview
Chronic venous congestion (CVC) of the liver, also referred to as congestive hepatopathy, is a hemodynamic disorder caused by impaired venous outflow from the hepatic circulation. This condition leads to blood pooling within the hepatic parenchyma, causing stasis and hypoxic injury that predominantly targets the centrilobular zone (Zone 3 of the liver acinus).

### Etiology
The hepatic veins empty into the inferior vena cava just inferior to the [[heart]], making the liver exquisitely vulnerable to venous backpressure.
Major causes include:
*   **[[Right-sided heart failure]]**: The most frequent underlying cause of chronic passive congestion.
*   **Cor pulmonale**: Right ventricular failure secondary to chronic pulmonary disease.
*   **Constrictive pericarditis**: Restricts right heart filling, leading to systemic venous backup.
*   **Tricuspid valve stenosis or regurgitation**: Direct mechanical causes of right atrial overload.
*   **[[Budd-Chiari syndrome]]**: Thrombosis or obstruction of the hepatic veins.
*   **Inferior vena cava obstruction**: Blocks outflow above the level of the liver.

*Mnemonic to remember the causes of Hepatic Congestion:* 
**R**ight **H**eart **C**an **B**ackup **T**erribly
**R** - Right-sided heart failure
**H** - [[Hepatic vein thrombosis]] (Budd-Chiari syndrome)
**C** - Constrictive pericarditis
**B** - Biventricular failure
**T** - Tricuspid stenosis

### Pathogenesis
Impaired venous return to the heart causes a retrograde increase in venous pressure that is directly transmitted to the hepatic veins and subsequently the central veins. This elevated pressure leads to extreme engorgement of the hepatic sinusoids. The sluggish blood flow results in profound localized hypoxia. Because [[Bilirubin Metabolism|hepatocytes]] in the centrilobular zone (Zone 3) are located furthest from the dual arterial and portal blood supply, they suffer the most severe hypoxic damage. Prolonged hypoxia and increased mechanical pressure inside the sinusoids eventually lead to centrilobular necrosis and subsequent [[fibrosis]].

### Morphologic Features
> [!warning] Diagram Alert
> macroscopic and microscopic features of nutmeg liver showing alternating pale and dark areas and zone 3 necrosis

**Gross Pathology**
*   **Congestive hepatomegaly:** The liver increases in size and weight, becoming distinctly palpable, and the liver capsule becomes tense.
*   **Nutmeg liver:** The sectioned surface reveals a highly characteristic mottled appearance that mimics the cross-section of a grated nutmeg seed.
*   **Dark regions:** These represent the congested, necrotic centrilobular regions that appear dark red-brown due to pooled, deoxygenated blood and hemorrhage.
*   **Pale regions:** These alternate with the dark zones and represent the viable, normal-colored tan or yellow periportal regions, which frequently undergo fatty change (steatosis) secondary to milder hypoxia.

**Microscopic Pathology**
*   **Vascular Distension:** There is marked dilatation and congestion of the central veins and the surrounding hepatic sinusoids.
*   **Centrilobular necrosis:** The hepatocytes in Zone 3 undergo ischemic coagulative necrosis and drop-out, heavily accompanied by local pooling of red blood cells (hemorrhage).
*   **Hemosiderin-laden macrophages:** The breakdown of stagnant erythrocytes leads to the release of iron, which is phagocytosed, depositing hemosiderin within local [[macrophages]] and [[Kupffer cells]].
*   **Periportal Viability:** Hepatocytes in Zone 1 (periportal) are relatively spared from irreversible necrosis due to better oxygenation but usually show degenerative changes like steatosis (fatty change).

*Mnemonic for Zone 3 vulnerability:* 
Remember **Zone 3 is the 3 C's**:
**C**entral vein location.
**C**ongestion is most severe here.
**C**hemicals and hypoxia hit this zone the hardest (due to the lowest oxygen tension).

### Complications and Sequelae

| Pathologic Stage | Characteristics |
| :--- | :--- |
| **Acute hepatic congestion** | Reversible distension of central veins and hepatic sinusoids with early hepatocyte degeneration, often coexisting with reduced cardiac output. |
| **Chronic venous congestion** | Established nutmeg liver morphology with marked centrilobular necrosis, hemorrhage, and functional impairment. |
| **Cardiac sclerosis / Cardiac cirrhosis** | Long-standing severe right-sided heart failure leads to progressive centrilobular fibrosis that bridges adjacent central veins, eventually culminating in full-blown cardiac cirrhosis. |

### Clinical and Laboratory Findings
*   Patients typically present with right upper quadrant pain, an enlarged, tender liver ([[Chronic Liver Disease|hepatomegaly]]), and signs of right-sided heart failure (e.g., peripheral edema, jugular venous distention).
*   Mild to moderate elevations in serum aminotransferases ([[Aspartate transaminase|AST]] and [[Alanine transaminase|ALT]]) are common due to hepatocyte injury.
*   In the setting of superimposed acute hypoperfusion (such as [[cardiogenic shock]] or severe ischemia), there can be massive elevations of ALT and AST mimicking acute [[Acute viral Hepatitis|viral hepatitis]] or toxic hepatitis.
*   Elevated serum [[alkaline phosphatase]] and a mild increase in serum [[bilirubin]] may be observed, sometimes causing clinical jaundice.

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
