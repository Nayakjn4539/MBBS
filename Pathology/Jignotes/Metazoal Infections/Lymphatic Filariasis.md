---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 312
---

# Lymphatic Filariasis

*   **Definition**: A parasitic infection caused by nematode worms belonging to the filarioidea family, leading to significant disease of the lymphatic system.
*   **Causative Organisms**:
    *   *[[Wuchereria bancrofti]]* (accounts for the majority of cases globally and in India).
    *   *[[Brugia malayi]]* (common in southwest India, responsible for ~90% of Brugia infections).
    *   *Brugia timori* (restricted to Indonesia).
*   **Vectors**: Transmitted to humans by the bite of infected female mosquitoes of the genera *Culex*, *Anopheles*, or *Aedes*.

### Life Cycle
Lymphatic filariasis involves two hosts to complete its life cycle:

1.  **[[Life cycle of Parasites|Definitive Host]] (Humans)**:
    *   Infective filarial larvae are deposited on the human skin during a mosquito blood meal.
    *   The larvae enter the host through the puncture wound and migrate to the lymphatic channels.
    *   They mature into **adult worms** (male and female) over a period of 5–18 months.
    *   Adult worms inhabit the lymphatics and can live for 5–10 years.
    *   After fertilization, female worms release numerous **[[Brugia Malayi#Microfilariae|microfilariae]]** into the venous blood (via large lymphatic ducts), which then reach the arterial circulation.
2.  **Intermediate Host (Mosquitoes)**:
    *   Mosquitoes ingest microfilariae during a blood meal.
    *   Inside the mosquito's stomach, microfilariae cast off their sheaths, penetrate the gut wall, and migrate to the thoracic muscles.
    *   They reside and grow into infective larvae over approximately 2 weeks.
    *   Mature infective larvae migrate to the mosquito's mouthparts, ready to be transmitted to the next human host.

> [!warning] Diagram Alert
> flowchart illustrating the life cycle of wuchereria bancrofti and brugia malayi in humans and mosquitoes

### Clinical Spectrum
The disease presents with a spectrum of clinical manifestations:

*   **Asymptomatic Infection**: Often associated with circulating microfilariae but no overt clinical symptoms.
*   **Recurrent Lymphadenitis**: Acute episodes of inflammation in the [[lymph nodes]] and lymphatic vessels.
*   **Chronic Lymphadenitis and [[Elephantiasis]]**: Long-standing infection leading to severe [[lymphedema]].
*   **[[Lymphatic Filariasis|Tropical Pulmonary Eosinophilia]]**: A distinct syndrome characterized by asthma-like respiratory symptoms and marked [[Pulmonary Eosinophilia|eosinophilia]], resulting from an immune response to microfilariae trapped in the lungs.

### Pathology and Morphology
*   **Lymphedema**: Chronic filariasis is characterized by persistent lymphedema of the extremities, scrotum, penis, or [[vulva]]. 
*   **[[Hydrocele]] and Lymph Node Enlargement**: Frequently observed due to lymphatic obstruction.
*   **Elephantiasis**: In severe and long-lasting infections, a chronically swollen leg or scrotum may develop tough subcutaneous fibrosis and epithelial hyperkeratosis. The skin assumes an elephant-hide appearance.
*   **Chylous Weeping / Chyluria**: Rupture of obstructed lymphatics can lead to weeping of chyle from the enlarged scrotum or the presence of chyle in the urine.
*   **Histopathology**: Elephantoid skin shows marked dilation of the dermal lymphatics, widespread lymphocytic infiltrates, and focal [[cholesterol]] deposits. Adult worms may be found in lymph node biopsies.

### Laboratory Diagnosis
A multimodal approach is used to confirm the diagnosis of lymphatic filariasis:

#### 1. Microscopic Examination of Blood Smears
Demonstration of microfilariae in the peripheral blood remains a standard diagnostic method. Blood is best collected at night due to the nocturnal periodicity of the parasites. 
*   **Thick Blood Smears**: Stained with Romanowsky stains (e.g., Giemsa stain, Leishman stain) to visualize the morphology of microfilariae.

| Morphological Feature | *Wuchereria bancrofti* | *Brugia malayi* |
| :--- | :--- | :--- |
| **Size** | ~300 μm × 8 μm | ~230 μm × 6 μm |
| **Hyaline Sheath** | Stains pink | Stains dark pink |
| **Body Curves** | Smooth, few curves | Kinky, irregular curves |
| **Nuclei Appearance**| Distinct nuclei in the central axis | Nuclei are crowded and blurred in outline |
| **Cephalic Space** | As long as it is broad | Twice as long as it is broad |
| **Tip of Tail** | Nuclei are absent at the tip; bent backwards | Shows two distinct nuclei |

#### 2. Rapid Immunochromatographic Test (ICT)
*   Highly sensitive and specific commercial test for detecting circulating filarial antigens of *Wuchereria bancrofti* in a finger-prick blood sample.
*   **Advantages**: Blood can be collected at any time of the day (no need to account for nocturnal periodicity). Remains positive even if microfilariae are not circulating, provided live adult worms are present. Test results are available in 10-15 minutes and remain positive for up to 18 months following successful therapy.
*   **Cross-reactivity**: Does not cross-react with *Brugia malayi*.

#### 3. Other Diagnostic Methods
*   **Fluid Examination**: Demonstration of microfilariae in hydrocele fluid or chylous urine.
*   **Histopathology**: Demonstration of adult worms in a lymph node biopsy.
*   **Molecular Methods**: Detection of parasite DNA using [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR). While highly sensitive and species-specific, it is expensive and labor-intensive for routine field use.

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
