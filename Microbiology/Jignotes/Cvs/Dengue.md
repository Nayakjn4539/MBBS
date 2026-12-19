---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 494
---
# Dengue

### Dengue Virus

**Dengue** is an acute, mosquito-borne viral infection caused by the **Dengue virus**. It ranges in severity from a mild, self-limiting febrile illness to life-threatening hemorrhagic fever and shock syndrome. 

#### Agent and Vector
*   **Family:** Flaviviridae
*   **Genus:** [[Dengue|Flavivirus]]
*   **Genome:** Positive-strand RNA, enveloped, icosahedral symmetry.
*   **Serotypes:** Four major serotypes exist (DEN-1 to DEN-4). A fifth serotype (DEN-5) was discovered in 2013.
*   **Vectors:**
    *   ***[[Medical Entomology Mosquitoes|Aedes aegypti]]***: Principal vector. It is a day-biter, a nervous feeder (bites multiple hosts to complete a meal), and breeds in domestic environments.
    *   ***Aedes albopictus***: Secondary vector. Found in peripheral urban areas; it is a concordant feeder.

---

### Pathogenesis
*   **Primary Infection:** Usually results in classic [[Dengue fever]] (mild or self-limiting).
*   **Secondary Infection (Re-infection):** Infection with a different serotype often leads to severe manifestations (DHF/DSS) due to **Antibody Dependent Enhancement (ADE)**.
    *   *Mechanism:* Pre-existing heterotypic (cross-reactive) antibodies from the first infection bind to the new virus but fail to neutralize it. Instead, the antibody-virus complex is easily taken up by [[macrophages]], leading to increased viral replication and a massive release of cytokines ("cytokine storm").

---

### Clinical Manifestations
The clinical course can be divided into classic, hemorrhagic, and shock syndrome presentations.

#### 1. Classic Dengue Fever (Break-bone Fever)
*   Sudden onset of high-grade, continuous fever.
*   Severe frontal headache and **retro-orbital pain**.
*   Severe muscle and joint pains (myalgia and arthralgia).
*   Maculopapular rash, lymphadenopathy.
*   Nausea, vomiting, and loss of appetite.

#### 2. Dengue Hemorrhagic Fever (DHF)
Characterized by the features of classic dengue plus:
*   **Hepatomegaly**.
*   **Thrombocytopenia** (Platelet count < 1 Lakh/mm³).
*   Raised hematocrit (packed cell volume) by >20% due to plasma leakage.
*   Hemorrhagic manifestations: Spontaneous bleeding from gums/nose/skin, and a **positive tourniquet test** (>20 petechial spots per square inch in the cubital fossa).

#### 3. Dengue Shock Syndrome (DSS)
All criteria of DHF are present, along with manifestations of circulatory failure (shock):
*   Rapid and weak pulse.
*   Narrow pulse pressure (< 20 mm Hg) or severe hypotension.
*   Cold, clammy skin and profound restlessness.

---

### 2009 WHO Classification
To improve clinical management, the WHO reclassified Dengue into two main stages based on severity:

#### Dengue (with or without warning signs)
*   **Probable Dengue:** Living/traveling in an endemic area with fever and two of the following: nausea/vomiting, rash, aches and pains, positive tourniquet test, or [[leukopenia]].
*   **Warning Signs** (require strict observation):
    *   Abdominal pain or tenderness.
    *   Persistent vomiting.
    *   Clinical fluid accumulation (ascites, pleural effusion).
    *   Mucosal bleeding.
    *   Lethargy or restlessness.
    *   Liver enlargement > 2 cm.
    *   Laboratory: Increase in hematocrit concurrent with a rapid decrease in platelet count.

#### Severe Dengue
Diagnosed if any of the following are present:
1.  **Severe plasma leakage:** Leading to shock (DSS) or fluid accumulation with respiratory distress.
2.  **Severe bleeding:** As evaluated by the clinician.
3.  **Severe organ involvement:** 
    *   Liver: AST or ALT ≥ 1000 IU/L.
    *   CNS: Impaired consciousness/encephalopathy.
    *   Heart or other organ dysfunctions.

> **Mnemonic for Severe Dengue Criteria: BLEED**
> **B** - Bleeding (severe)
> **L** - Leakage of plasma (shock/respiratory distress)
> **E** - Elevated AST/ALT (>1000)
> **E** - Encephalopathy (impaired consciousness)
> **D** - Dysfunction of other organs (heart, kidneys)

---

### Laboratory Diagnosis

| Method | Description |
| :--- | :--- |
| **Antigen Detection** | Detection of **NS1 antigen** in the blood is the gold standard for early diagnosis (Day 1 to 5). It is performed via ELISA or Immunochromatographic test (ICT). |
| **Antibody Detection** | **MAC-ELISA** detects specific IgM antibodies (appears after 5 days), confirming recent infection. IgG antibodies indicate a past infection. |
| **Molecular Methods** | **Real-time RT-PCR** detects and quantifies viral RNA. It is the most sensitive/specific assay and can identify the specific viral serotype. |
| **Virus Isolation** | Culture via inoculation into mosquito cell lines or suckling mice (mostly for research/epidemiology). |
| **Non-specific Findings** | Leukopenia, thrombocytopenia (< 100,000/mm³), elevated liver enzymes, and elevated hematocrit. |

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of Antibody Dependent Enhancement (ADE) in secondary Dengue infection

---

### Treatment
*   There is no specific antiviral therapy available.
*   **Supportive Care:** Maintenance of hydration and replacement of plasma losses with intravenous fluids.
*   **Electrolyte Management:** Correction of metabolic and electrolyte disturbances.
*   **Blood Products:** Platelet transfusion or whole blood transfusion if significant bleeding or extreme thrombocytopenia occurs.
*   *Note:* Avoid Aspirin or NSAIDs due to the risk of bleeding; paracetamol is the drug of choice for fever and pain.

---

### Prevention
*   **Vector Control:** Elimination of breeding sites for the *[[Community Medicine/Jignotes/COMMUNICABLE DISEASES/Aedes aegypti index|Aedes mosquito]]*, use of insecticides, and personal protection (repellents, bed nets).
*   **Vaccines:** A live-attenuated tetravalent vaccine based on a chimeric yellow fever-dengue virus (**CYD-TDV**) has been developed and approved in several endemic countries, though its use is restricted based on prior serostatus.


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
