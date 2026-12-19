---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 429
---
# Fournier's Gangrene

### Definition
Fournier's Gangrene is a specific form of **[[Inflammatory Conditions of Skin#Necrotising Fasciitis|necrotising fasciitis]]** involving the [[perineum]], scrotum, and external genitalia. It is a rapidly progressive, life-threatening surgical emergency characterized by infective **synergistic gangrene** of the subcutaneous tissues and superficial fascia.

### Etiology and Microbiology
This condition is a **polymicrobial infection** caused by the synergistic action of aerobic and anaerobic organisms.
*   **Aerobes:** Consume oxygen, creating a hypoxic environment favorable for anaerobes. Common agents: *[[E. coli]]*, *[[Klebsiella]]*, *Staphylococcus*.
*   **Anaerobes:** Thrive in the hypoxic environment and produce gas (causing crepitus) and toxins. Common agents: *Bacteroides*, *Clostridium*, *Streptococci*.

### Risk Factors
The condition often follows trivial trauma or perianal infections. Key predisposing factors include:
*   **[[Diabetes Mellitus]]** (Most common and significant association)
*   **Immunocompromise** ([[HIV  AIDS|HIV]], malignancy, chemotherapy)
*   **Alcoholism**
*   **Perianal/Perineal sepsis** (e.g., perianal abscess, [[fistula-in-ano]])
*   **Urethral trauma** or urethral strictures (extravasation of urine)

### Pathophysiology
1.  **Entry:** Bacteria enter through a breach in the skin or mucosa (perianal or urogenital).
2.  **Spread:** Infection spreads rapidly along the fascial planes (Colles' fascia of the perineum, Dartos fascia of the scrotum, Scarpa's fascia of the abdominal wall).
3.  **Thrombosis:** Bacterial toxins cause **infective endarteritis** and thrombosis of the subcutaneous nutrient vessels.
4.  **Gangrene:** The overlying skin, deprived of blood supply, undergoes ischaemic necrosis and gangrene.

> [!warning] Diagram Alert
> anatomical drawing showing the continuity of Colles' fascia with Scarpa's fascia, illustrating how infection spreads from the perineum up to the abdominal wall

> **Important Anatomical Note:** The Testis and [[Urethra]] are usually **spared** during the necrotizing process.
> *   *Reason:* They possess an independent blood supply (Testicular artery from the Aorta) which does not thrombose, unlike the vessels supplying the scrotal skin and fascia (Pudendal branches).

### Clinical Features
The presentation can be deceptive initially but progresses fulminantly.

**Symptoms:**
*   **Pain:** Often out of proportion to physical findings in the early stage.
*   Swelling and redness of the scrotum or perineum.
*   Fever and chills.

**Signs:**
*   **Oedema:** Massive swelling of the scrotum/penis.
*   **Colour change:** Skin turns dusky, purple, and finally black (gangrene).
*   **Crepitus**: Palpable subcutaneous gas (surgical emphysema) due to gas-forming organisms.
*   **Discharge:** Foul-smelling, purulent fluid ("dishwater pus") oozing from necrotic areas.
*   **[[Hospital Infection Control|Sepsis]]**: Tachycardia, hypotension, and signs of septic shock.

### Diagnosis
Diagnosis is primarily **clinical**. Do not delay surgical intervention for imaging.
*   **Clinical Exam:** Presence of necrotic tissue, crepitus, and extreme tenderness.
*   **Imaging:**
    *   **Ultrasound:** May show subcutaneous gas (scrotal wall thickening) before it is clinically palpable.
    *   **CT Scan:** Useful to determine the extent of the spread (e.g., into the retroperitoneum or abdominal wall), but should not delay debridement in obvious cases.

### Management
Immediate resuscitation and urgent surgical intervention are mandatory.

#### 1. Resuscitation
*   **IV Fluids:** Aggressive fluid resuscitation to manage [[septic shock]] and hypovolemia.
*   **Correction of electrolytes:** Manage hyperglycemia (in diabetics) and acidosis.

#### 2. Antibiotic Therapy
Start broad-spectrum intravenous antibiotics immediately, covering gram-positive, gram-negative, and anaerobic organisms.
*   *Example regimen:* [[Piperacillin]]-[[Tazobactam]] + [[Clindamycin]] (for toxin suppression) + [[Vancomycin]] (if MRSA suspected).
*   *Alternative:* [[Meropenem]] or [[Imipenem]].

#### 3. Surgical Management (The Cornerstone)
*   **Urgent Surgical Debridement:**
    *   Excision of all necrotic and non-viable tissue is essential.
    *   **Rule of thumb:** "Cut until you see healthy, bleeding tissue."
    *   Testes are usually left exposed (hanging) but viable.
    *   Repeat debridement (second-look surgery) is often required after 24–48 hours to ensure infection control.
*   **Diversion:**
    *   Urinary: Suprapubic catheterization may be needed to divert urine away from the wound.
    *   Faecal: A [[Colostomy]] may be required if the anal sphincter is involved or if there is massive perineal contamination.

#### 4. Adjuncts
*   **Hyperbaric Oxygen Therapy (HBOT):** May be used post-debridement to inhibit anaerobic growth and promote healing (recent updates suggest benefit).
*   **Vacuum-Assisted Closure (VAC):** Used once the wound is clean to promote granulation tissue.

#### 5. Reconstruction
Once the infection is controlled and healthy granulation tissue appears:
*   Skin grafting (Split-thickness skin grafts).
*   Scrotal reconstruction or thigh pouches for burying the testes.

### Complications
| Complication | Description |
| :--- | :--- |
| **Systemic** | Sepsis, Multiple Organ Dysfunction Syndrome (MODS), [[Acute renal failure\|Renal Failure]], [[Diabetic Ketoacidosis]] |
| **Local** | Loss of scrotal skin, chronic pain, scarring, sexual dysfunction |

### Comparison: Gangrene Types
| Feature | Fournier's Gangrene | Meleney's Gangrene |
| :--- | :--- | :--- |
| **Site** | Scrotum, Perineum | Abdominal wall |
| **Etiology** | Polymicrobial (Synergistic) | Polymicrobial (Synergistic) |
| **Key Risk** | Diabetes Mellitus | Post-abdominal surgery |
| **Key Sign** | Scrotal necrosis, spared testis | Ulcer with undermined edges |

---
### Mnemonic for Management
**"DEAD"**
*   **D**ebridement (Immediate and aggressive)
*   **E**mpiric Antibiotics (Broad spectrum)
*   **A**irway/Hemodynamic support (Resuscitation)
*   **D**iabetes control (Manage the underlying cause)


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
