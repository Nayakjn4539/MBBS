---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 210
---
# Mumps virus

### Classification
The Mumps virus is a medically important viral pathogen belonging to the following taxonomic hierarchy:
*   **Family:** Paramyxoviridae
*   **Subfamily:** Paramyxovirinae
*   **Genus:** Rubulavirus

### Morphology and Structure
The Mumps virus shares structural similarities with other members of the Paramyxoviridae family but possesses distinct surface proteins.
*   **Genome:** Contains a non-segmented, negative-strand RNA (single-stranded) genome.
*   **Shape and Size:** Pleomorphic, roughly spherical virus particle measuring 100–300 nm in diameter.
*   **Nucleocapsid:** Possesses a helical nucleocapsid surrounded by a host-derived lipid envelope.
*   **Envelope Proteins:**
    *   **HN protein:** A larger glycoprotein spike that possesses both hemagglutinin and neuraminidase activities. It facilitates the binding of the virus to host cells.
    *   **F protein:** The [[fusion protein]] facilitates the fusion of the [[HIV infection of T cell#Viral Envelope|viral envelope]] with the host cell membrane, allowing viral entry into the cytoplasm where replication occurs.

> [!warning] Diagram Alert
> Schematic structure of Mumps virus showing helical nucleocapsid, lipid envelope, and projecting HN and F glycoprotein spikes

### Pathogenesis and Transmission
*   **Source of Infection:** Clinical and subclinical human cases. Humans are the only natural host; there is no animal reservoir.
*   **Transmission:** Primarily spreads via respiratory droplets, direct contact with infected saliva, and contaminated fomites.
*   **Replication and Spread:** 
    1.  **Primary Replication:** Occurs in the nasal mucosa or upper respiratory tract epithelium.
    2.  **Lymphatic Spread:** The virus infects mononuclear cells and spreads to regional lymph nodes.
    3.  **Viremia:** Spills over into the bloodstream, causing a generalized viremia.
    4.  **Target Organs:** The virus has a high affinity for glandular epithelium and localizes in the [[salivary glands]] (especially the parotid glands), testes, [[ovaries]], [[pancreas]], and the [[central nervous system]] (CNS).

### Clinical Manifestations
The incubation period is highly variable, averaging around 19 days (range 7–25 days). Up to one-third of infections are subclinical or present with non-specific symptoms like fever, myalgia, and anorexia.
*   **Parotitis:** The classic presentation is acute, non-suppurative bilateral or unilateral enlargement of the parotid gland.

#### Complications of Mumps
**Mnemonic to remember Mumps complications: M-U-M-P-S**
*   **M** - [[Acute Bacterial Meningitis|Meningoencephalitis]] / Aseptic meningitis
*   **U** - Unilateral nerve deafness (rare)
*   **M** - Male sterility (due to bilateral orchitis)
*   **P** - [[Acute Pancreatitis|Pancreatitis]] / Parotitis
*   **S** - Swollen testes ([[Epididymo-orchitis]]) / Swollen ovaries (Oophoritis)

*   **Epididymo-orchitis:** A painful inflammation of the testes that occasionally results in male sterility if bilateral.
*   **Oophoritis:** Inflammation of the ovaries occurring in about 5% of infected post-pubertal women.
*   **Pancreatitis:** Occurs in ~4% of infections and may rarely lead to the development of diabetes.
*   **Aseptic Meningitis:** The Mumps virus frequently invades the CNS. In "atypical mumps," parotitis may be completely absent, and the patient may present directly with aseptic meningitis.

### Laboratory Diagnosis
In epidemic situations or classic presentations, diagnosis is largely clinical. When laboratory confirmation is necessary, the following methods are used:

| Diagnostic Method | Description & Specifics |
| :--- | :--- |
| **Specimen Collection** | Buccal swab or oral swab (ideal), saliva, [[cerebrospinal fluid]] (CSF), urine, or blood. Massaging the parotid gland for 30 seconds prior to swabbing enhances viral yield. |
| **Direct Antigen Detection** | Performed on exfoliated cells using direct immunofluorescence (Direct IF) with specific [[monoclonal antibodies]]. |
| **Virus Isolation** | Inoculation into monkey kidney cell lines. Viral growth is identified by cytopathic effect (cell rounding and giant cell formation) or by hemadsorption. The shell vial technique is used for rapid detection (1–2 days). |
| **Serology** | Detection of IgM antibodies (indicates acute infection) or a four-fold rise in IgG antibodies using [[Enzyme-Linked Immunosorbent Assay\|ELISA]], [[Neutralization Tests#Neutralization Test\|neutralization test]], or hemagglutination inhibition test. |
| **Molecular Methods** | Reverse-transcription PCR (RT-PCR) detects viral RNA and is highly sensitive and specific. |

### Treatment and Prevention
*   **Treatment:** There are no specific antiviral drugs available for the Mumps virus. Management is strictly supportive and symptomatic. Mumps immunoglobulin is not effective for treatment or post-exposure prophylaxis.
*   **Immunity:** Complete recovery is the norm, and natural infection confers lifelong immunity.
*   **Vaccination:** 
    *   A live attenuated vaccine is the primary method of prevention.
    *   The most common strain utilized globally is the Jeryl Lynn strain. (Other strains include Urabe and L-Zagreb).
    *   The vaccine is administered in combination as the MMR vaccine (Measles, Mumps, Rubella) or MMR-V (with Varicella).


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
