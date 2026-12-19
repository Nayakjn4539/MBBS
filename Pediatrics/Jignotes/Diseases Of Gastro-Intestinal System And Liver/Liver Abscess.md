---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 280
---

# Liver Abscess

### Etiology and Associations

*   **[[Amoebiasis]]**: The most heavily detailed cause of liver abscess is extra-intestinal infection by *[[Entamoeba histolytica]]*. Less than 1% of infected persons develop an [[amoebic liver abscess]].
*   **Parasitic Infestations**: A wandering adult *[[Ascaris lumbricoides]]* worm can enter the biliary tract and cause a liver abscess, alongside [[Post-Hepatic Jaundice|obstructive jaundice]] and [[Acute Pancreatitis|pancreatitis]].
*   **Structural Anomalies**: A hepatic abscess can present as a complication of untreated choledochal cysts (especially in older children and adults) due to biliary stasis and recurrent cholangitis.

### Pathogenesis of Amoebic Liver Abscess

*   Trophozoites of *Entamoeba histolytica* invade the intestinal mucosa and spread to the liver via the portal circulation.
*   They produce lesions with surprisingly little local inflammatory reaction, eventually coalescing into an abscess due to tissue destruction by various cellular products.
*   Usually, the abscess is **single** and located in the **right lobe of liver**.
*   The contents of the abscess are characteristically described as **"anchovy sauce"** or "chocolate brown thick fluid", which contains lysed red blood cells.

### Clinical Features

A liver abscess should be heavily suspected in a child presenting with pyrexia of unknown origin accompanied by [[Chronic abdominal pain|abdominal pain]].
*   **Constitutional Symptoms**: High-grade intermittent [[fever]], malaise, and a toxic look. 
*   **Gastrointestinal**: Severe abdominal pain (especially in the right hypochondrium) and preceding history of [[Epidemiology & control of acute diarrheal disease|diarrhea]] or dysentery (often 2-3 weeks prior to systemic symptoms).
*   **Local Signs**:
    *   Tender [[Chronic Liver Disease|hepatomegaly]] (liver is enlarged, firm, and exquisite tenderness is noted on palpation/punch).
    *   Reactionary changes in the adjacent right lung or pleura, leading to diminished breath sounds and restricted mobility of the diaphragm on the right side.
    *   Mild [[jaundice]] or pallor may be present.

### Complications

*   Rupture into the [[Peritoneal Fluid|abdominal cavity]] leading to acute [[peritonitis]].
*   Rupture into the thoracic cavity or pleural space leading to [[empyema thoracis]].

### Investigations

*   **Ultrasonography of abdomen**: The imaging modality of choice. Identifies the size, location (often near the dome of the diaphragm in the right lobe), and number of abscesses.
*   **Needle Aspiration**: Diagnostic and therapeutic; yields the characteristic "chocolate brown thick fluid" (anchovy sauce pus).
*   **Blood tests**: Characterized by prominent [[leukocytosis]] (e.g., TLC 20,000/cumm with neutrophilia) and a normocytic normochromic [[Definition and Classification of Anemia|anemia]].
*   **[[Liver function tests]]**: Commonly abnormal due to hepatic parenchyma involvement.
*   **Stool Examination**: Detection of amoebic trophozoites or cysts in fresh stool confirms the primary intestinal source.
*   **Serology**: Tests like indirect haemagglutination are highly sensitive and widely used for confirming systemic amoebic infections.

> [!warning] Diagram Alert
> Flowchart detailing the clinical approach and management of a child presenting with right upper quadrant pain, fever, and hepatomegaly, leading to the diagnosis and step-wise treatment of a liver abscess

### Treatment

**Medical Management**
*   **Tissue Amoebicides**: Essential for eradicating the systemic/extraintestinal infection.
    *   **[[Metronidazole]]** and **[[Tinidazole]]** are the primary drugs of choice.
    *   **[[Dehydroemetine]]** or **[[Emetine]]**: Reserved for severe cases (requires hospitalization).
    *   **[[Chloroquine]]**: Highly concentrated in the liver and is specifically indicated and useful for an amoebic liver abscess.
*   **Luminal Amoebicides**: All patients must additionally receive luminal agents like **Iodoquinol**, **[[Paromomycin]]**, or **Antiamoebic Drugs** to eradicate intestinal carriage.
*   **Supportive Care**: Management of fever, pain, and maintenance of adequate hydration and nutrition.

**Surgical Management**
*   Surgical drainage or aspiration is recommended if there is a **poor response after a week of medical treatment** with amoebicidal drugs.

**Mnemonic for Amoebic Liver Abscess characteristics:**
Remember **"ANCHOR"**
*   **A** - Anchovy sauce pus
*   **N** - Necrosis with little initial inflammation
*   **C** - Chloroquine is highly effective
*   **H** - Hepatomegaly (tender)
*   **O** - Only one (usually single abscess)
*   **R** - Right lobe preference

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
