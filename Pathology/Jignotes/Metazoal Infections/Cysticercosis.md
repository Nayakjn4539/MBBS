---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 309
---

# Cysticercosis

#### Etiopathogenesis
*   **Causative Agent:** Cysticercosis is a parasitic infection caused by the tissue-invading larval stage of the pork tapeworm, [[Taenia solium]]. 
*   **Larval Stage:** The infective larval form that encysts in human tissues is clinically known as Cysticercus cellulosae.
*   **Transmission:** Human cysticercosis develops after the accidental ingestion of the **eggs** of *Taenia solium*. 
*   **Exception:** Ingestion of eggs from the beef tapeworm ([[Taenia saginata]]) does **not** lead to human cysticercosis, as these eggs are not infectious to humans.

#### Clinical Features
The manifestations of the disease are dictated by the anatomical site of larval encystment.

*   **Intestinal Infestation:** The presence of an adult tapeworm in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] can result in non-specific symptoms such as abdominal pain, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and loss of appetite.
*   **[[Neurocysticercosis]]:** This represents the most severe and life-threatening manifestation, arising from the involvement of the brain. The clinical signs are contingent upon the exact location, size, and number of cysts. Common neurological presentations include:
    1.  [[Epilepsy]] (convulsions/seizures)
    2.  [[Hydrocephalus]]
    3.  Signs of increased intracranial pressure
    4.  Blurred vision and other focal neurologic disturbances

#### Laboratory and Radiological Diagnosis
Accurate diagnosis relies on a combination of serological assays, advanced imaging, and sometimes histopathology.

| Diagnostic Modality | Specific Tests / Findings | Diagnostic Value |
| :--- | :--- | :--- |
| **Serologic Tests** | Indirect hemagglutination assay (IHA) | Has a sensitivity of about 80%; a titer of ≥ 1:64 indicates cysticercosis. |
| | Glycoprotein immunoblot assay | Newer, highly sensitive, and highly specific test; particularly useful for confirming neurocysticercosis. |
| **Radiologic Studies** | X-ray | Helpful in identifying older, calcified cysts in muscle and soft tissues. |
| | [[Computed Tomographyscan\|Computed tomography]] (CT) scans | Imaging modality of choice for localizing lesions and diagnosing neurocysticercosis in the brain. |
| **Histopathology** | Tissue biopsy | Excisional biopsy of a lesion can definitively demonstrate the Cysticercus cyst on morphological examination. |

> [!warning] Diagram Alert
> Microscopic appearance of a Cysticercus cyst in H&E stained tissue section showing the larval scolex and bladder wall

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
