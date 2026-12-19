---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 562
---

# ParaInfluenza

### Parainfluenza Virus

**Classification and Virology**
*   **Family:** Paramyxoviridae.
*   **Genera:**
    *   **Respirovirus:** Contains Human parainfluenza virus type 1 and Human parainfluenza virus type 3.
    *   **Rubulavirus:** Contains Human parainfluenza virus type 2 and Human parainfluenza virus type 4.
*   **Morphology:**
    *   **Size & Shape:** 100–300 nm in diameter, pleomorphic, generally spherical virions.
    *   **Genome:** Single-stranded, negative-sense, unsegmented RNA (ssRNA).
    *   **Nucleocapsid:** Exhibits helical symmetry.
    *   **Envelope:** Possesses a lipid envelope derived from the host cell membrane.
    *   **Surface Spikes (Glycoproteins):**
        *   **HN glycoprotein:** Possesses both hemagglutinin and neuraminidase activities, which are essential for binding and attachment to the host cell receptors. Unlike the [[Influenza virus]], these activities are not subject to antigenic shift.
        *   **F glycoprotein (Fusion protein):** Mediates membrane fusion, facilitating the entry of the virus into the host cell cytoplasm.

> [!warning] Diagram Alert
> Schematic representation of the morphology of Parainfluenza virus highlighting the helical nucleocapsid, lipid envelope, HN glycoprotein spikes, and F glycoprotein spikes

**Epidemiology and Transmission**
*   **Transmission Route:** The virus is transmitted primarily via the respiratory route through direct salivary contact, respiratory droplets from sneezes or coughs, and large-droplet aerosols.
*   **Target Population:** It is a major cause of lower respiratory tract disease in young children and infants. It is an important cause of outbreaks in pediatric wards, day care centers, and schools.
*   **Incubation Period:** Usually ranges from 5 to 6 days.

**Pathogenesis and Clinical Manifestations**
The virus multiplies locally in the respiratory mucosa and causes varying degrees of respiratory manifestations without significant systemic spread. 

| Parainfluenza Virus Type | Primary Clinical Manifestations |
| :--- | :--- |
| **Type 1 and Type 2** | The principal cause of **[[Croup]]** (also formally known as **Laryngotracheobronchitis**). Presents with hoarseness, fever, inspiratory stridor, and a harsh, barking, non-productive cough. |
| **Type 3** | A major cause of **[[Bronchiolitis]]** and **[[Pneumonia]]** primarily seen in infants (< 1 year of age). |
| **Type 4** | Generally associated with mild **Upper respiratory tract infections** affecting both children and adults. |

*   *Other Manifestations:* Parainfluenza viruses are also frequent agents of the common cold across all age groups, Rhinitis, Sinusitis,,, and are widely implicated as pathogens causing [[Atypical pneumonia]].

*Mnemonic for Clinical Manifestations of Parainfluenza:*
*   **Types 1 & 2:** Makes a sound like a **Zoo** (Barking seal cough of Croup).
*   **Type 3:** Affects the respiratory **Tree** (Bronchiolitis and Pneumonia).
*   **Type 4:** Just a minor **Snore** (Mild Upper respiratory tract infection).

**Laboratory Diagnosis**
*   **Specimen Collection:**
    *   The ideal specimens include nasal washes, nasopharyngeal aspirates, bronchoalveolar lavage fluid, and lung tissue.
    *   Specimens must be processed immediately and should not be allowed to dry out.
*   **Antigen Detection:**
    *   Rapid presumptive diagnosis can be established by detecting viral antigens in exfoliated epithelial cells from the nasopharynx using a **direct immunofluorescence test** (Direct-IF).
*   **Viral Isolation (Culture):**
    *   The virus is cultured in **Primary monkey kidney cell lines** or continuous cell lines like LLC-MK2.
    *   The virus typically produces little or no cytopathic effect.
    *   Viral growth is confirmed by **hemadsorption** (using guinea pig erythrocytes) or utilizing the **shell vial technique** for rapid detection.
*   **Molecular Methods:**
    *   **Reverse transcriptase PCR** (RT-PCR) is highly sensitive and specific for detecting viral RNA in clinical samples.
*   **Serology:**
    *   Detection of serum antibodies using [[neutralization tests]], hemagglutination inhibition tests (HAI), or [[Enzyme-Linked Immunosorbent Assay|ELISA]]. 
    *   A four-fold rise in IgG titer between acute and convalescent sera, or the presence of specific IgM, indicates active infection.

**Treatment and Prevention**
*   **Treatment:**
    *   There are no specific antiviral drugs recommended for Parainfluenza infections.
    *   Management relies purely on symptomatic treatment and supportive care (e.g., maintaining airway patency in severe croup).
*   **Prevention:**
    *   Currently, there is no vaccine or preventive drug available for this group of viruses.
    *   General infection control practices, such as routine hand hygiene and contact isolation in healthcare facilities, are advised to prevent transmission.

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
