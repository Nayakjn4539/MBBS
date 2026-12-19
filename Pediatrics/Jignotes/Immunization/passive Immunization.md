---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 187
---

# Passive Immunization

### Definition and Core Principles
Passive immunization is the artificial or natural process of inducing immunity by transferring pre-formed [[antibodies]] against an infectious agent from an exposed individual or animal to a susceptible host. 

*   **Onset and Duration:** It provides immediate protection, but the protection is of a short duration because the transferred antibodies naturally degrade over time, leading to waning of immunity. 
*   **Efficacy:** The overall level of protection provided by passive immunization is generally not as robust or durable as the host's own active immune response.

> [!warning] Diagram Alert
> flowchart showing the classification of passive immunization into human and animal sources with examples

### Classification of Passive Immunization
Passive immunity can be acquired from human or animal sources, either naturally or artificially.

#### 1. Human Sources
*   **Natural Transfer:** Transplacental transfer of maternal immunoglobulins from the mother to the fetus during pregnancy.
*   **General Non-Specific Pooled Immunoglobulin:** Formulations derived from pooled human plasma, such as [[Immunoglobulins|intravenous immunoglobulin]] (IVIG). These preparations contain >90% monomeric [[IgG]] with trace amounts of [[IgA]] and [[IgM]], representing the antibody repertoire of a large donor pool. 
*   **Specific Human Immunoglobulins:** Targeted antibodies extracted from humans hyperimmunized against a specific infectious agent (e.g., antirabies globulin, antitetanus globulin).

> **Mnemonic:** To remember the common specific human immunoglobulins, remember **H-R-T-V** (Heavy Rain Threatens Villages):
> *   **H** - Hepatitis B immunoglobulin
> *   **R** - Rabies immunoglobulin
> *   **T** - Tetanus immunoglobulin
> *   **V** - Varicella Zoster immunoglobulin

#### 2. Animal Sources
*   **Pooled Animal Sera:** Formulations derived from animals (usually horses) hyperimmunized against toxins, such as anti-diphtheritic serum (diphtheria antitoxin).
*   **Antivenoms:** Polyvalent anti-snake venom derived from enzyme-refined horse serum.

### Clinical Applications and Dosages

The following table outlines the common agents used in passive immunization, their indications, and specific clinical details:

| Agent | Source / Type | Indications & Dosage | Key Side Effects / Remarks |
| :--- | :--- | :--- | :--- |
| **Anti-RhD Immunoglobulin** | Specific Human | Antenatal prophylaxis for Rh-negative mothers: 300 µg IM single dose at 28 weeks and within 72 hrs of delivery. | Local reactions, fever, joint pain, nausea, itching. |
| **Human Rabies Specific Immunoglobulin** | Specific Human | Post-exposure prophylaxis (within 24 hr): 20 units/kg (half infiltrated at the bite site, half IM in the gluteal region) given with the [[rabies vaccine]]. | Headache, vomiting, chills, rash. |
| **Human Tetanus Specific Immunoglobulin** | Specific Human | Prophylactic: 250 IU IM. Therapeutic: 30–300 IU/kg IV. | Headache, vomiting, chills, rash. |
| **Varicella Zoster Immunoglobulin** | Specific Human | Post-exposure prophylaxis: 125 U/kg IM within 48–72 hr of exposure to [[HSV Infection\|varicella]]. | Pain at injection site, [[hypersensitivity]]. |
| **Hepatitis B immunoglobulin** | Specific Human | Post-exposure prophylaxis: 0.06 mL/kg IM (maximum 3–5 mL) within 7 days of exposure. | [[Clotting Factors\|Coagulopathy]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]]. |
| **Human Normal Immunoglobulin** | Pooled Human | Attenuation of [[measles]] in contacts (0.25 mL/kg IM within 6 days of exposure); [[Hepatitis A]] prophylaxis (0.02–0.04 mL/kg IM). | Contraindicated in [[IgA deficiency]]. |
| **Intravenous Immunoglobulin (IVIG)** | Pooled Human | Primary immunodeficiency (400–500 mg/kg IV every 3–4 weeks); [[Kawasaki disease]] (2 g/kg single dose); Idiopathic thrombocytopenic purpura. | Anaphylactic reactions, aseptic meningitis (<1%), chills, rigors. |
| **Diphtheria Antitoxin** | Animal Sera | Pharyngeal/laryngeal disease of 48 hr duration: 20,000–40,000 units IV. Extensive disease >3 days: 80,000–120,000 units IV. | Contraindicated in IgA deficiency; risk of coagulopathy. |
| **Tetanus Antitoxin** | Animal Sera | Prophylactic: 3000–5000 U SC/IM. Therapeutic: 10,000 U IM/IV. | Serum sickness, [[anaphylaxis]]. |
| **Anti-snake Venom** | Animal Sera | Mild: 5 vials (50 mL). Severe: 15–20 vials (150–200 mL). Infused slow IV. | Requires testing for horse serum allergy; risk of serum sickness and anaphylaxis. |

### Important Precautions and Interactions

*   **Risk of Anaphylaxis and Serum Sickness:** Administration of animal-derived sera (like anti-snake venom and tetanus antitoxin) carries a high risk of serum sickness and anaphylaxis. Clinicians must exclude horse serum allergy using intradermal testing before administration. Human-derived IVIG can also trigger anaphylactoid reactions and IgE-mediated anaphylaxis; infusions must be started slowly and monitored closely.
*   **IgA Deficiency:** Formulations containing trace amounts of IgA, such as diphtheria antitoxin and human normal immunoglobulin, are strictly contraindicated in patients with known IgA deficiency due to the risk of severe anaphylaxis against the foreign IgA.
*   **Interaction with Live Vaccines:** Passive immunization can interfere with the host's ability to mount an immune response to [[live attenuated vaccines]]. Live vaccines should be postponed until at least 3 months after stopping immunosuppressive treatments, or after receiving specific immunoglobulins, to avoid blunting the vaccine's efficacy. For example, children who cannot receive live vaccines should instead receive human normal immunoglobulin after exposure to measles, or varicella-zoster immunoglobulin after exposure to [[chickenpox]].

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
