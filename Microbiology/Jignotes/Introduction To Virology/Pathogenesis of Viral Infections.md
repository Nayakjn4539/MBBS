---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 176
---

# Pathogenesis of Viral Infections

### Viral Pathogenesis at the Cellular Level

The primary pathogenic manifestations of a viral infection occur at the cellular level. Depending on the nature of the virus and the host cell, several distinct overlapping responses can be recognized. 

#### Types of Cellular Infection
1. **Abortive infection (Failed Infection):** 
   * Occurs when a virus infects non-permissive cells (lacking surface receptors or necessary enzymes for viral replication). 
   * Alternatively, caused by infection with a defective virus.
   * Result: No progeny virus is produced, and the host cell typically survives.
2. **Lytic infection (Cell Death):** 
   * The virus actively replicates and inhibits host cellular [[DNA Replication|DNA synthesis]], [[Inhibitors of RNA Synthesis\|RNA synthesis]], and protein synthesis. 
   * Result: The host cell dies, releasing a brood of progeny viruses that repeat the replication process in neighboring cells.
3. **Persistent infection (Non-lytic Infection):**
   * The host cell is permissive, and the infection is productive (progeny are continuously released, often via budding).
   * Result: The host cell is not killed immediately and its antigenic specificity may be altered, but it continues to multiply and function.
4. **[[Iceberg Phenomenon\|Latent infection]]:**
   * The viral genome persists inside the host cell without production of infectious progeny virus. 
   * Result: The virus remains dormant but can undergo reactivation under specific conditions (e.g., [[Herpes simplex virus]] in sensory neurons).
5. **Cell transformation:**
   * Certain viruses integrate their genetic material into the host genome or interact with antioncoproteins (e.g., [[p53 protein]], pRb protein).
   * Result: Transformation of normal cells into malignant cells (e.g., [[Human Papilloma Virus|Human papillomavirus]]).

#### Cytopathic Effect (CPE)
Cytopathic effect refers to any visible morphological change in the appearance of an infected cell.
* **Characteristics:** Cell rounding, disintegration, or formation of multinucleated giant cells (syncytia).
* **Clinical Utility:** The pattern and time of onset of CPE in tissue culture help in the presumptive identification of specific viral pathogens.

#### Inclusion Bodies
[[Pathogenesis of Viral Infections#Inclusion Bodies|Inclusion bodies]] are aggregates of virions or viral proteins that confer altered staining properties to the host cell. They can be intranuclear, intracytoplasmic, or both.

| Type of Inclusion | Pathogen | Characteristic Appearance/Name |
| :--- | :--- | :--- |
| **Intracytoplasmic** | [[Rabies virus]] | Negri bodies (eosinophilic) |
| **Intracytoplasmic** | Poxvirus | Guarneri bodies |
| **Intranuclear** | Herpes simplex virus | Cowdry type A bodies |
| **Intranuclear** | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] | Owl's eye inclusions (perinuclear & intranuclear) |
| **Both** | [[Measles virus]] | Warthin-Finkeldey cells (multinucleated giant cells) |

---

### Systemic Pathogenesis of Viral Infections

The progression of a viral disease within the host follows a highly structured, sequential pathway from entry to shedding.

> [!warning] Diagram Alert
> Flowchart demonstrating the stages of systemic viral pathogenesis from the portal of entry, through primary and secondary viremia, to target organ infection and final shedding

**Mnemonic to remember the stages of systemic viral pathogenesis:**
* **E**very **P**erson **V**isits **R**esorts **S**eeing **T**ourists **S**mile
  * **E**ntry 
  * **P**rimary replication
  * **V**iremia (Primary)
  * **R**eticuloendothelial system replication
  * **S**econdary viremia
  * **T**arget organs
  * **S**hedding

#### Stages of Infection within the Host
1. **Portal of entry:** Viruses enter the body through specific routes, identical to bacterial infections (e.g., respiratory tract, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], urogenital tract, or skin abrasions).
2. **Primary site replication:** The virus multiplies locally at the site of entry or in the adjacent regional lymph nodes. This stage often initiates a silent, localized infection or mild early symptoms.
3. **Primary viremia:** The newly multiplied virus spills over from the primary site or lymphatics into the bloodstream. The virus may travel free in the plasma or be cell-associated (in [[lymphocytes]] or [[macrophages]]).
4. **Secondary site replication:** Viruses in the blood are transported to the reticuloendothelial system (RES), which includes the bone marrow, [[spleen]], liver, and blood vessel endothelium. Here, significant secondary multiplication acts as a central focus for amplification.
5. **Secondary viremia:** Amplified viruses spill over from the RES back into the bloodstream, resulting in heavy viral loads and the onset of systemic, non-specific symptoms (like fever and myalgia).
6. **Target organs:** Via the bloodstream, the virus reaches specific target organs (e.g., [[central nervous system]], skin, lungs, kidney) characteristic of that viral species, causing the classic disease symptoms. *Note: Certain viruses, like the Rabies virus, bypass viremia and reach the target organ via neuronal spread.*
7. **Viral shedding:** To maintain the chain of transmission, viruses are shed from specific tissues. This is often the primary site of infection and can occur before systemic symptoms become apparent.
   * *Respiratory secretions* (e.g., [[Influenza virus]])
   * *Feces* (e.g., [[Poliovirus]], [[Acute Diarrhoeal Diseases|Rotavirus]])
   * *Blood and bodily fluids* (e.g., Hepatitis B virus, [[Human immunodeficiency virus]])

---

### Host Immune Responses

The termination of an acute viral infection and eventual viral clearance depends on both non-specific and specific components of the host immune system.

#### Non-Specific Immune Responses
* **[[Natural killer cells]] (NK cells):** Mediate the earliest immune response through non-specific killing of virus-infected cells.
* **[[Interferons]]:** [[Cytokines]] (specifically Interferon-alpha and Interferon-beta) that exhibit potent antiviral activity, preventing the replication of viruses in surrounding uninfected cells.
* **[[Macrophage activation]]:** Enhances phagocytic ability and stimulates the release of further cytokines.

#### Specific Immune Responses
* **[[Cell Mediated Immunity]]:** The most critical response for intracellular pathogens. Cytotoxic T lymphocytes (CD8+ T cells) recognize viral peptides displayed on the surface of infected cells and induce cytolysis. This eliminates the "factories" before they can release progeny viruses.
* **[[Humoral immunity]]:** B cells produce neutralizing antibodies directed against viral capsid proteins or envelope glycoproteins. These antibodies inactivate free extracellular viruses and prevent them from attaching to new host cell receptors.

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
