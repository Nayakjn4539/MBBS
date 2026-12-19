---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 627
---

# Acute Liver Failure

### Acute Liver Failure (Fulminant Hepatic Failure)

Acute liver failure, also commonly referred to as Fulminant hepatic failure, is defined as a sudden and severe loss of hepatic function occurring within 4 weeks of the onset of a precipitating illness, characteristically in the absence of any pre-existing liver disease. Other clinical definitions describe it as an acute liver disease that presents with hepatic encephalopathy within 2 to 3 weeks of the very first symptom. If the disease follows a more protracted course over several months, it is labelled as submassive hepatic necrosis or subacute hepatic necrosis.

#### Etiology and Causes
The underlying causes of acute liver failure are diverse, ranging from infectious agents to chemical toxicities. 

*   **Viral hepatitis:** Major hepatotropic viruses including HBV, HCV, HAV, and HEV can precipitate massive liver necrosis.
*   **Drug toxicity:** Common culprits include [[acetaminophen]] (paracetamol), non-steroidal anti-inflammatory drugs (NSAIDs), [[isoniazid]], [[halothane]], and antidepressants.
*   **Poisonings and Toxins:** Accidental or intentional ingestion of severe hepatotoxins.
*   **Hypoxic injury:** Severe ischemic damage or circulatory shock leading to profound liver cell death.
*   **Massive Tumor Infiltration:** Extensive infiltration of the liver by malignant tumors.
*   **Reye's syndrome:** A rare condition causing fulminant liver failure and encephalopathy, classically seen in children with a viral illness who have been administered aspirin.

> **Mnemonic for Causes of Acute Liver Failure: F-A-I-L-U-R-E**
> *   **F** - Fulminant viral hepatitis (HAV, HBV, HCV, HEV)
> *   **A** - Acetaminophen toxicity & Antidepressants
> *   **I** - Isoniazid 
> *   **L** - Liver infiltration (Malignant tumors)
> *   **U** - Unfortunate poisonings & Toxins
> *   **R** - Reye's syndrome
> *   **E** - Extreme hypoxic injury

#### Clinical Manifestations
The clinical presentation of acute liver failure is a consequence of the liver's inability to perform its vast metabolic, synthetic, and excretory functions:
1.  **[[Jaundice]]:** Rapidly progressive yellowish discoloration of tissues due to the failure of [[Bilirubin Metabolism|hepatocytes]] to metabolize and excrete bilirubin.
2.  **Hepatic encephalopathy:** Neurological decline ranging from confusion to coma, primarily driven by elevated blood ammonia levels that are no longer cleared by the liver.
3.  **Coagulopathy:** Severe bleeding tendencies due to impaired synthesis of vital coagulation factors.
4.  **Hepatorenal syndrome:** Rapidly developing renal failure secondary to the profound physiological shifts in severe liver disease.

#### Morphology
The gross and microscopic evaluation of the liver reveals massive destruction of the hepatic parenchyma. 

> [!warning] Diagram Alert
> Gross and microscopic features of massive and submassive hepatic necrosis

**Gross Features:**
*   The liver is markedly small and shrunken, often weighing precipitously low between 500-700 grams.
*   The hepatic capsule appears loose and wrinkled due to the dramatic loss of underlying parenchymal mass.
*   The cut surface displays extensive areas of muddy-red and yellow necrosis—a presentation historically referred to as acute yellow atrophy.
*   Irregular patches of green bile staining are often evident throughout the necrotic tissue.

**Microscopic Features:**
Histologically, fulminant necrosis is divided into two major forms depending on the extent of the damage:

| Feature | Submassive Necrosis | Massive Necrosis |
| :--- | :--- | :--- |
| **Extent of Damage** | Large groups of hepatocytes are wiped out but parts of the lobule may survive. | Entire liver lobules are completely necrotic with virtually no surviving hepatocytes. |
| **Zonal Involvement** | Primarily affects zone 3 (centrilobular area) and zone 2 (mid zone). | Panlobular involvement (involves all zones). |
| **Reticulin Framework** | Collapsed, but structural outlines may be partially maintained. | Completely collapsed and condensed. |
| **Regeneration** | Regeneration is more orderly and may result in the restoration of normal architecture. | Normal regeneration is impossible; remaining portal tracts show proliferated bile ductules plugged with bile and severe inflammation. |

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
