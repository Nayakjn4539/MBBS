---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 203
---

# Poliomyelitis

Poliomyelitis (commonly known as polio) is an acute viral illness capable of causing a wide spectrum of clinical presentations, ranging from a mild, self-limiting infection to severe [[acute flaccid paralysis]] (AFP).

#### Etiology and Epidemiology
*   **Causative Agent:** [[Poliovirus]], an enterovirus belonging to the Picornaviridae family. 
*   **Serotypes:** There are three serotypes (Types 1, 2, and 3). Type 1 is the most common cause of paralytic disease.
*   **Transmission:** Spreads from person to person primarily via the faecal-oral route.
*   **Susceptibility:** Unimmunized children, particularly between 6 months and 3 years of age, are the most susceptible. 

#### Clinical Manifestations
In 90–95% of infected individuals, the poliovirus infection remains completely asymptomatic (inapparent). In the remaining cases, it manifests in one of three clinical syndromes:

**1. Abortive Poliomyelitis**
*   Presents as a minor illness with non-specific symptoms.
*   *Features:* Low-grade fever, sore throat, vomiting, abdominal pain, and malaise.
*   *Outcome:* Rapid recovery with absolutely no paralysis.

**2. Non-Paralytic Aseptic Meningitis**
*   Presents with features of meningeal irritation following a prodrome similar to the abortive form.
*   *Features:* Headache, neck, back, and leg stiffness. The child may be drowsy and irritable.
*   *Key Clinical Sign:* **Tripod sign** (the child sits up resting on both arms extended behind them to support the stiff spine).
*   *Outcome:* Resolves without paralysis.

**3. Paralytic Poliomyelitis**
Occurs in approximately 1% of infected individuals. Symptoms classically present in a "biphasic" pattern (a minor illness, followed by a symptom-free interval, and then a major illness).
*   *Major Illness Features:* High-grade fever, severe muscle pain and stiffness, followed by the rapid onset of flaccid paralysis which is usually complete within 72 hours.
*   *Subtypes of Paralytic Polio:*
    *   **Spinal Poliomyelitis:** Accounts for nearly 80% of paralytic cases. Results from a lower motor neuron lesion involving the anterior horn cells of the spinal cord. Paralysis is distinctly **asymmetrical**. The sensory system remains completely intact. Affected muscles are tender, floppy, and show absent or diminished deep tendon reflexes.
    *   **Bulbar Poliomyelitis:** Involves the lower cranial nerves. Causes facial paralysis, dysphagia (difficulty swallowing), speech issues, and respiratory insufficiency. It is life-threatening due to the risk of airway obstruction and respiratory muscle failure.
    *   **Bulbospinal Poliomyelitis:** A combination of both bulbar and spinal involvement.

> [!warning] Diagram Alert
> flowchart showing the clinical spectrum and progression of poliovirus infection from asymptomatic exposure to paralytic disease

#### Disease Progression and Complications
*   **Recovery Phase:** As the acute phase subsides (over 4 weeks), recovery begins in the paralyzed muscles. Maximum recovery occurs within the first 6 months, but slow improvements can continue for up to 2 years.
*   **Post-polio residual paralysis:** If paralysis persists beyond 2 years, no further neurological recovery is expected. The affected muscles undergo severe atrophy.
*   *Long-term deformities:* [[Pes cavus]], talipes, [[Marfan Syndrome|scoliosis]], and ultimate shortening of the affected limb.

#### Differential Diagnosis: Poliomyelitis vs. Guillain-Barré Syndrome (GBS)
| Feature | Poliomyelitis | [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy\|Guillain-Barré syndrome]] |
| :--- | :--- | :--- |
| **Fever at onset** | Present (often biphasic) | Absent (may have prodromal illness earlier) |
| **Symmetry of Paralysis** | **Asymmetric** | Symmetrical (Ascending) |
| **Sensory System** | Intact (may have diffuse myalgias) | Variable / Impaired in a stocking-glove distribution |
| **Progression** | Rapid (complete within 72 hours) | Progresses over days to 4 weeks |

#### Investigations and Diagnosis
*   **Stool Culture (Gold Standard):** Poliovirus can be isolated from stool specimens. Excretion is highest in the first 2 weeks.
*   **Cerebrospinal Fluid Analysis (CSF):** 
    *   Appearance: Clear or slightly hazy.
    *   Cells: 50 to a few hundred cells/mm³ with lymphocytic predominance.
    *   Biochemistry: Normal glucose, but elevated protein content (leading to a characteristic cyto-albumino dissociation in later stages).
*   **Serology:** Paired serum samples tested for neutralizing antibodies showing a rising titre.

#### Management
Treatment is entirely supportive, focusing on limiting damage and preventing complications. 
*   **Acute Phase:**
    *   Complete bed rest.
    *   Proper positioning of the affected limb to prevent early contractures.
    *   Use of moist heat and analgesics to relieve muscle pain and fever.
    *   **CRITICAL AVOIDANCE:** *Massage and intramuscular injections must be strictly avoided during the acute phase as they can exacerbate nerve damage and paralysis.*
*   **Bulbar Involvement:** Requires immediate hospitalization, continuous intensive monitoring, and potentially mechanical ventilation or airway protection.
*   **Recovery Phase:** Extensive physiotherapy and passive range-of-motion exercises. Use of orthosis (calipers) for ambulation. Orthopaedic surgery may be required later for fixed deformities and contractures.

> **Mnemonic for Acute Polio Management: POLIO**
> **P** - **P**roper positioning & Physiotherapy (later)
> **O** - **O**bserve for bulbar/respiratory signs
> **L** - **L**umbar puncture & Lab (stool) for diagnosis
> **I** - **I**M injections & massage strictly avoided
> **O** - **O**rthopedics/Orthosis for residual deformities

#### Prevention and AFP Surveillance
*   **Vaccination:** The disease is vaccine-preventable using the Trivalent oral polio vaccine (OPV) and the Inactivated polio vaccine (IPV). Mass immunization strategies include National Immunization Days (Pulse Polio Immunization) where doses of OPV are repeatedly administered to children aged 0–5 years.
*   **Acute Flaccid Paralysis Surveillance (AFP):**
    *   Crucial for the global polio eradication initiative.
    *   Defined as the sudden onset of flaccid weakness in any child <15 years of age.
    *   Requires immediate reporting, investigation within 48 hours, and collection of **two stool specimens 24 hours apart** (ideally within 14 days of paralysis onset).
    *   Stool specimens are transported maintaining a strict cold chain to designated laboratories for viral isolation on specific cell lines (like L20B).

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
