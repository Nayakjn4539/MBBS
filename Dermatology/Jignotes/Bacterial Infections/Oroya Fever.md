---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 63
---

# Oroya Fever

## Etiology and Transmission
*   **Pathogen:** Caused by Bartonella bacilliformis, which are aerobic, fastidious, [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]]. 
*   **Vector:** The disease is transmitted to humans via the bite of an infected sandfly.

## Pathogenesis and Clinical Features
*   **Cellular Tropism:** In acute Oroya fever, the bacteria characteristically invade and attach themselves to circulating [[Red Cells|erythrocytes]] (red blood cells).
*   **Vascular Effects:** A unique feature of the [[Bartonella Henselae|Bartonella]] genus is its ability to induce vascular proliferation in the host, which clinically manifests in the later cutaneous phase known as [[verruga peruana]].
*   **Coinfection Risk:** The acute phase of the infection carries a very high mortality rate if left untreated, primarily because patients develop a severe vulnerability to a secondary [[Enteric Fever|Salmonella]] coinfection.

> [!warning] Diagram Alert
> life cycle of bartonella bacilliformis showing transmission via sandfly vector, erythrocyte invasion phase causing oroya fever, and subsequent capillary endothelial proliferation phase causing verruga peruana

## Diagnosis
Because Bartonella species are notably difficult to culture in a standard laboratory setting, tissue identification and molecular techniques are paramount. 

*   **Blood Smear:** The definitive diagnosis of Oroya fever is made by identifying the bacteria within or attached to circulating erythrocytes using a Giemsa stain.
*   **Tissue Staining:** The bacilli stain poorly with standard tissue Gram stains. Instead, modified silver stains, particularly the Warthin-Starry stain, are required to visualize the organisms in tissue biopsies.
*   **Advanced Imaging and Molecular Testing:** If routine and silver staining methods are negative, electron microscopy and [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] ([[PCR]]) are highly effective diagnostic alternatives.

## Management and Prevention

| Modality | Recommendations | Rationale |
| :--- | :--- | :--- |
| **Primary Pharmacotherapy** | [[chloramphenicol]] (2 g/day) | Selected as the treatment of choice specifically because it covers the highly fatal secondary Salmonella coinfection. |
| **Prevention** | Personal protection measures | Strict protection from sandfly bites is the most critical preventative strategy. |

### Helpful Mnemonic
To easily recall the core features of Oroya fever, remember: **O**ld **B**art **S**wallowed **S**ome **C**hloramphenicol!
*   **O** = Oroya fever
*   **B** = Bartonella bacilliformis
*   **S** = Sandfly vector
*   **S** = Salmonella (deadly coinfection)
*   **C** = chloramphenicol (drug of choice)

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
