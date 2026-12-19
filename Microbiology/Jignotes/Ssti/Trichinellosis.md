---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 587
---

# Trichinellosis

### Etiology and Classification
Trichinellosis (also known as trichinosis) is a zoonotic infection caused by the somatic nematode [[Trichinella spiralis]]. 

*   **Phylum:** Nematoda
*   **Class:** Adenophorea
*   **Superfamily:** Trichinelloidea
*   **Family:** Trichinellidae
*   **Predominant Species:** *Trichinella spiralis* (most common in humans). Other species primarily infect animals but can rarely infect humans (e.g., *T. pseudospiralis*, *T. nativa*).
*   **Nature:** It is a viviparous nematode (gives birth to live larvae rather than laying eggs).

### Hosts and Transmission
Unlike most other helminths, Trichinella spiralis completes its entire life cycle within a single host. 
*   **Hosts:** [[Japanese Encephalitis|Pigs]], rats, bears, and humans. The same animal acts as both the **definitive host** (harboring adult worms in the intestine) and the **intermediate host** (harboring encysted larvae in striated muscles).
*   **Mode of Transmission:** Humans acquire the infection accidentally by the ingestion of raw or undercooked pork or wild animal meat containing encysted larvae.

> [!warning] Diagram Alert
> Life cycle of Trichinella spiralis showing ingestion of encysted meat, maturation in the human intestine, and larval migration to striated muscles

### Pathogenesis and Life Cycle
The disease progresses through distinct phases based on the life cycle of the parasite within the human body.

1.  **Enteric Phase (Intestinal Phase):**
    *   Following ingestion of infected meat, the encysted larvae are freed from cysts by gastric acid and pepsin.
    *   They invade the small intestinal mucosa and develop into adult male and female worms within 2 days.
    *   After fertilization, the female worm releases live filariform larvae (viviparous) into the intestinal submucosa.
2.  **Systemic Phase (Migration and Muscle Encystment):**
    *   The newly born larvae enter the lymphatic system and bloodstream, disseminating throughout the body.
    *   They preferentially invade active striated muscle fibers (e.g., diaphragm, deltoid muscle, pectoral muscles, [[extraocular muscles]], and tongue).
    *   Inside the muscle fiber, the larva coils up and becomes enveloped in a fibrous capsule derived from the host cell, forming a nurse cell. The encysted larvae can remain viable for years, eventually undergoing calcification.

### Clinical Features
The clinical presentation depends on the phase of the infection and the worm burden.

*   **Intestinal Stage (1-2 days post-infection):**
    *   Often asymptomatic in light infections.
    *   Moderate/heavy infections cause gastroenteritis, abdominal pain, nausea, vomiting, and diarrhea.
*   **Systemic and Muscular Stage (1-6 weeks post-infection):**
    *   **Skin and Soft Tissue Manifestations:** Periorbital edema (classic sign), facial swelling, maculopapular rash, and splinter hemorrhages under the fingernails.
    *   **Musculoskeletal Manifestations:** Severe myalgia (muscle pain), muscle tenderness, weakness, and joint pain. Difficulty in breathing or swallowing may occur if the diaphragm or pharyngeal muscles are heavily infected.
    *   **Systemic Symptoms:** High-grade fever (up to 104°F), chills, and profound weakness.
*   **Severe Complications:** [[Myocarditis]] (larvae migrate through the heart but do not encyst there, causing severe inflammation), encephalitis, and pneumonitis. 

*Mnemonic for Trichinellosis Presentation:*
**TRICH**
**T** – **T**hick muscles (Myositis / Myalgia)
**R** – **R**aw pork ingestion
**I** – **I**ntestinal phase (diarrhea first)
**C** – **C**PK elevated (Creatine phosphokinase)
**H** – **H**emorrhages (Splinter) & **H**igh [[Pulmonary Eosinophilia|eosinophilia]]

### Laboratory Diagnosis
Diagnosis is based on a combination of clinical history (consumption of raw pork), blood work, serology, and definitive tissue diagnosis.

#### 1. Blood Parameters
| Test | Expected Findings |
| :--- | :--- |
| **Complete Blood Count** | Marked peripheral blood eosinophilia (>90% of symptomatic patients; peaks at 2–5 weeks and lasts 4–8 weeks); elevated WBC count (Leukocytosis). |
| **Serum Muscle Enzymes** | Elevated creatine phosphokinase (CPK) and [[lactate dehydrogenase]] (LDH) due to muscle destruction. |

#### 2. Definitive Diagnosis (Parasite Detection)
| Diagnostic Modality | Details |
| :--- | :--- |
| **Muscle Biopsy** | Obtaining at least 1g of muscle tissue near the tendon insertions (e.g., deltoid muscle or gastrocnemius). |
| **Direct Slide Technique** | Fresh muscle tissue is compressed between two glass slides and examined microscopically for coiled larvae. |
| **Enzymatic Digestion** | Muscle mass is digested with [[trypsin]], freeing the larvae for easier microscopic detection (better yield than direct slide). |
| **Histopathology** | Tissue sections stained with Hematoxylin and Eosin stain (H&E) to visualize encysted larvae inside the nurse cells. |

> [!warning] Diagram Alert
> Microscopic view of Trichinella spiralis cyst within human striated muscle tissue, stained with Hematoxylin and Eosin

#### 3. Immunodiagnosis and Additional Tests
*   **Serology:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] or Countercurrent immunoelectrophoresis (CIEP) detects specific antibodies. Usually becomes positive 2 weeks after infection. Helps confirm diagnosis but does not differentiate past from present infection.
*   **Skin Test:** Bachman intradermal test uses an antigen extract from the larvae. An immediate hypersensitivity reaction indicates a positive result.
*   **Animal Inoculation:** The suspected infected meat or patient biopsy can be fed orally to laboratory rats. The rats are later examined for *T. spiralis* larvae in their diaphragm. 
*   **Radiology:** X-ray imaging may detect calcified muscle cysts in chronic/late-stage infections.

### Treatment and Management
Treatment strategy depends heavily on the severity of the infection and the stage at which the patient presents. Anti-parasitic drugs are highly effective against adult worms in the gut but have limited efficacy against encysted larvae.

| Infection Severity | Management Strategy |
| :--- | :--- |
| **Mild Infection** | Symptomatic treatment: Bed rest, antipyretics, and [[Teratology and prescribing in pregnancy#Analgesics\|analgesics]]. |
| **Moderate Infection** | Anti-helminthics: [[Mebendazole]] or [[Albendazole]]. These drugs eradicate the enteric stages (adult worms) to prevent further larval release. |
| **Severe Infection** | Anti-helminthics + Systemic [[Glucocorticoids]]. Corticosteroids (e.g., [[prednisolone]]) are crucial to suppress the severe inflammatory response associated with larval migration, especially to prevent life-threatening myocarditis and CNS involvement. |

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
