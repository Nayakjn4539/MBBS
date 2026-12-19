---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Spleen
up: 331
---
# Idiopathic Throbocytopenic Purpura

# Idiopathic Thrombocytopenic Purpura (ITP)

**Definition:**
Idiopathic Thrombocytopenic Purpura (also known as Immune Thrombocytopenic Purpura) is an acquired haematological disorder characterized by the development of antiplatelet antibodies (usually **IgG**) which damage the patient's own [[platelets]].

**Pathophysiology:**
*   **Antibody Production:** The [[spleen]] is the primary source of antiplatelet antibody production.
*   **Sequestration:** These antibodies coat the platelets, rendering them susceptible to destruction.
*   **Destruction:** Sensitized platelets are sequestered earlier and faster than normal in the spleen. They are destroyed by macrophage phagocytosis within the splenic reticuloendothelial system.

> [!warning] Diagram Alert
> Flowchart showing the pathophysiology of ITP: Production of IgG antibodies -> Coating of platelets -> Phagocytosis by splenic macrophages -> Thrombocytopenia

### Classification

| Feature | **Acute ITP** | **Chronic ITP** |
| :--- | :--- | :--- |
| **Age Group** | Mostly seen in **children** | Disease of **adults** |
| **Onset** | Sudden onset | Insidious/Gradual |
| **Course** | Short, self-limiting (often follows viral infection) | Long duration, cyclic attacks |
| **Relapses** | Rare | Relapses occur with increasing severity |
| **Gender** | Equal distribution | More common in females |

### Clinical Features

The disease manifests primarily through haemorrhages of varying severity.

**Symptoms:**
*   **Cutaneous Bleeding:**
    *   **[[Hemorrhagic Disorders|Purpura]]:** Purpuric patches in the skin are the main manifestation.
    *   **Ecchymoses:** Large bruises, seen mainly in dependent areas due to increased intravascular pressure.
    *   **Petechiae:** Pinpoint round spots that appear on the skin.
*   **Mucosal Bleeding:**
    *   **[[Etiology and Management of Epistaxis|Epistaxis]]** (Nose bleeds).
    *   **Bleeding gums** or bleeding from oral mucous membranes.
    *   **Menorrhagia** in women.
*   **Prolonged Bleeding:** Sustained bleeding from trivial wounds or trauma.
*   **Rare Manifestations:**
    *   Urinary and Gastrointestinal tract haemorrhages are rare.
    *   **Haemarthrosis** (bleeding into joints) is rare (unlike [[Genetic Counseling and Screening|Haemophilia]]).
    *   **Intracranial haemorrhage**: Rare, but it is the most frequent cause of death in ITP.

**Physical Signs:**
*   **General:** The patient may appear normal apart from the mucocutaneous bleeding signs.
*   **Spleen:**
    *   The spleen is **hardly ever palpable**.
    *   If palpable, it is just palpable and never hugely enlarged.
    *   **Clinical Pearl:** A huge splenomegaly makes the diagnosis of thrombocytopenic purpura **improbable** (look for leukaemia or [[portal hypertension]]).

### Diagnosis and Investigations

**1. Clinical Test: Hess Tourniquet Test**
*   **Method:** A sphygmomanometer cuff is applied to the upper arm and inflated to a pressure just below the systolic blood pressure (or midway between systolic and diastolic) for **10 minutes**.
*   **Positive Result:** Appearance of more than **20 petechiae** in a 3 cm diameter circle in the cubital fossa.
*   **Significance:** Indicates capillary fragility and platelet dysfunction.

**2. Laboratory Investigations:**
*   **Complete Blood Count (CBC):**
    *   **Platelets:** Severely reduced (Thrombocytopenia).
    *   **Hb/WBC:** Usually normal unless there is significant blood loss leading to [[Definition and Classification of Anemia|anaemia]].
*   **Peripheral Smear:** Shows reduced platelet number; RBCs and WBCs are typically normal.
*   **Bone Marrow Biopsy**:
    *   Shows normal or increased numbers of **megakaryocytes** (platelet precursors).
    *   Essential to rule out marrow failure (e.g., aplastic anaemia) or infiltration (e.g., leukaemia).
*   **Coagulation Profile:** Bleeding time is prolonged; PT and APTT are usually normal.

### Treatment

**Medical Management:**
*   **Corticosteroids:** First-line therapy to suppress immune response.
*   **[[Immunoglobulins|Intravenous Immunoglobulin]] (IVIG):** To saturate Fc receptors and prevent platelet destruction.
*   **Platelet Transfusion:** Only in life-threatening haemorrhage (as transfused platelets are rapidly destroyed).

**Surgical Management: [[Splenectomy]]**
*   **Rationale:** Removes the primary site of platelet destruction and the major source of antibody production.
*   **Indications:**
    *   Failure of medical therapy (steroid-resistant).
    *   Relapse after initial response to steroids.
    *   Chronic ITP with severe symptoms.
    *   Intolerance to steroid side effects.
*   **Outcome:** Usually results in a rapid rise in platelet count.

---
**Mnemonic for ITP Features:** **P-L-A-T-E-L-E-T**
*   **P**urpura/Petechiae
*   **L**ow platelet count
*   **A**ntiplatelet antibodies (IgG)
*   **T**ourniquet test positive
*   **E**pistaxis/Ecchymosis
*   **L**arge spleen is **absent**
*   **E**xclude other causes (marrow biopsy)
*   **T**reat with Steroids/Splenectomy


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
