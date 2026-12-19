---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 311
---

# Trichinella spiralis

#### Overview and Classification
Trichinella spiralis is a somatic nematode (roundworm) belonging to the class Adenophorea. It is the causative agent of [[trichinellosis]] (also known as [[trichinosis]]), a zoonotic infection primarily acquired by consuming the undercooked meat of infected animals, especially domestic pigs. 

#### Morphology
*Trichinella spiralis* is unique among nematodes due to its specific morphological and reproductive traits:
*   **Adult Worms**: The female worm is larger (3–4 mm) than the male worm (1.5 mm). 
*   **Reproduction**: They are viviparous, meaning they do not lay eggs; instead, the fertilized female directly discharges larval forms.
*   **Larval Stages**: There are four larval stages (L1–L4).
    *   **Newborn Larva (L1)**: Measures 80 µm and possesses a stylet in its esophagus (a spear-like organ that facilitates cell penetration).
    *   **Infective L1 Larva**: Grows up to 1 mm inside muscle tissue. It remains tightly coiled, which gives the species its name "spiralis".

#### Life Cycle
Trichinella spiralis is unique because all stages of development (adult, reproductive, and larval encystment) occur within a single host, but the parasite requires ingestion by a new host to continue its propagation.

*   **Host**: [[Japanese Encephalitis|Pigs]] and other carnivores (e.g., bears, rats, walruses) are the optimal and principal hosts. Humans act as an accidental host (or dead-end host).
*   **Infective Form**: Encysted L1 larva located in the skeletal muscle of the host.
*   **Mode of Transmission**: Ingestion of raw or undercooked meat (primarily pork) containing the infective larvae.

> [!warning] Diagram Alert
> life cycle of trichinella spiralis showing ingestion of encysted meat by human, release of larvae in stomach, maturation into adults in small intestine, and migration of newborn larvae to skeletal muscle to form nurse cells

**Stages of Development in Host**:
1.  **Ingestion & Excystation**: Following ingestion, gastric acid and pepsin release the L1 larvae from the muscle cysts.
2.  **Intestinal Maturation**: Larvae invade the small intestine mucosa and rapidly mature into adult worms (within 2 days).
3.  **Multiplication**: Adults mate, and the females discharge newborn L1 larvae directly into the [[intestinal mucosa]].
4.  **Migration**: Larvae enter the bloodstream and lymphatic system, disseminating throughout the body.
5.  **Encystment**: Larvae actively invade skeletal muscle cells (acting as an obligate intracellular anaerobic parasite). 
    *   *Note*: Encystment occurs **only** in skeletal muscle (not in [[cardiac muscle]] or smooth muscle).
    *   The parasite's esophageal gland secretions alter host DNA, modifying the muscle cell into a nurse cell within 20 days. This cell is surrounded by [[blood vessels]] to nourish the parasite, allowing it to survive for years.

#### Pathogenesis and Clinical Features
The clinical presentation of trichinellosis correlates with the parasite's life cycle stages and the overall worm burden. 

| Disease Stage | Pathogenesis | Clinical Manifestations |
| :--- | :--- | :--- |
| **Intestinal Phase** | Penetration of the intestinal mucosa by maturing larvae and adult worms. | Nausea, vomiting, diarrhea, abdominal pain, and mild fever. |
| **Muscle Phase** (Migration & Encystment) | Larval dissemination and invasion of striated muscle causing intense [[Termination of Acute Inflammatory Response\|inflammatory response]]. | Severe myalgia, muscle tenderness, fever, periorbital edema, and splinter hemorrhages. |
| **Severe Complications** | Larvae migrating through tissues where they cannot encyst (e.g., heart, brain). | [[Myocarditis]] (a major cause of fatality), [[Rabies\|encephalitis]], and respiratory failure. |

> **Mnemonic for Trichinosis:**
> **TRICH**
> **T** – **T**issue cysts in skeletal muscle
> **R** – **R**aw pork ingestion
> **I** – **I**ntestinal symptoms precede muscle symptoms
> **C** – **C**PK elevated / **C**ardiac involvement (Myocarditis)
> **H** – **H**igh [[Pulmonary Eosinophilia|eosinophilia]]

#### Laboratory Diagnosis
Definitive diagnosis is typically established through a combination of clinical history (consumption of raw meat), blood tests, and imaging or biopsy.

*   **Muscle Biopsy**: The definitive gold standard.
    *   **Sample Site**: Biopsies are ideally taken near the tendon insertions of the deltoid muscle, biceps, or gastrocnemius.
    *   **Direct Slide Technique**: Fresh muscle tissue is compressed between two glass slides and examined under a microscope for coiled larvae.
    *   **Histopathology**: Routine Hematoxylin and Eosin stain (H&E) can demonstrate encysted larvae and surrounding eosinophilic inflammation.
    *   **Enzymatic Digestion**: Treating the muscle mass with trypsin before mounting yields better detection sensitivity.
*   **Serology (Antibody Detection)**: 
    *   [[Enzyme-Linked Immunosorbent Assay|ELISA]] and Countercurrent immunoelectrophoresis (CIEP) detect parasite-specific antibodies (positive after 2 weeks of infection).
*   **Blood Tests**: 
    *   Marked peripheral blood eosinophilia.
    *   Elevated white blood cell count (WBC).
    *   Elevated muscle enzymes (e.g., Creatine Phosphokinase / CPK).
*   **Skin Test**: The Bachman intradermal test shows immediate hypersensitivity.
*   **Animal Inoculation**: Feeding infected muscle tissue to rats to demonstrate larval development (rarely used clinically).

#### Treatment
Management depends on the stage and severity of the infection.

*   **Mild Infection**: Symptomatic treatment with bed rest, [[Teratology and prescribing in pregnancy#Analgesics|analgesics]], and antipyretics.
*   **Antiparasitic Therapy**: [[Albendazole]] or [[Mebendazole]] are the drugs of choice. They are highly effective against adult worms in the intestine and migrating larvae, but less effective against fully encysted larvae.
*   **Severe Infection**: [[Glucocorticoids]] (corticosteroids) must be added to the antiparasitic regimen to manage severe myositis and life-threatening myocarditis caused by larval migration and dying parasites.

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
