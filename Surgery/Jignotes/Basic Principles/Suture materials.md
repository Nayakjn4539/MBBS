---
status: pending
tags: []
subject: Surgery
topic: Basic Principles
up: 12
---

# Suture Materials

Sutures are broadly classified based on their origin (natural vs. synthetic), structure (monofilament vs. multifilament/braided), and their fate in the body (absorbable vs. non-absorbable). The choice of suture depends on the tissue being approximated, the healing time required, and the risk of [[surgical site infection]].

> [!warning] Diagram Alert
> Classification chart of suture materials dividing them into Absorbable/Non-absorbable and Natural/Synthetic subgroups

### 1. Absorbable Sutures

These materials lose their tensile strength over time and are eventually broken down by the body.
*   **Natural Absorbable:** Broken down by **enzymatic degradation** (proteolysis). This provokes a significant inflammatory response.
*   **Synthetic Absorbable:** Broken down by **hydrolysis** (reaction with water). This causes minimal tissue reaction.

**Table 1: Absorbable Suture Materials**

| Suture Material | Type | Structure | Absorption Profile / Tensile Strength | Common Clinical Uses | Key Features |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Catgut** (Plain) | Natural | Twisted/ Monofilament | **Strength:** 5–7 days<br>**Absorption:** Enzymatic | Subcutaneous fat, Ligation of small vessels | Made from sheep submucosa or beef serosa. High tissue reaction. Rarely used now. |
| **Chromic Catgut** | Natural | Twisted/ Monofilament | **Strength:** 10–14 days<br>**Absorption:** Enzymatic (slower than plain) | Circumcision, Muscle approximation | Treated with chromium salts to delay absorption and reduce tissue reaction. |
| **Polyglactin 910** (Vicryl) | Synthetic | **Braided** (Multifilament) | **Strength:** 50% at 3 weeks<br>**Absorption:** 60–90 days (Hydrolysis) | Bowel anastomosis, Ligation, Subcutaneous tissue | Violet or undyed. Good handling and knot security. Coated to reduce drag. |
| **Polyglycaprone 25** (Monocryl) | Synthetic | **Monofilament** | **Strength:** 50% at 1 week<br>**Absorption:** 90–120 days | **Subcuticular sutures**, Soft tissue approximation | High pliability. Excellent for cosmetic closures as it causes minimal reaction. |
| **Polydioxanone** (PDS) | Synthetic | **Monofilament** | **Strength:** Retains strength for 6 weeks<br>**Absorption:** 180 days (Hydrolysis) | **Rectus sheath** closure (mass closure), Abdominal wall, Dirty wounds | Delayed absorption. Useful in tissues that heal slowly or in presence of infection. Violet or clear. |
| **Polyglycolic Acid** (Dexon) | Synthetic | Braided | **Strength:** High initial strength<br>**Absorption:** Hydrolysis | General soft tissue approximation | First synthetic absorbable suture. High friction coefficient. |

---

### 2. Non-Absorbable Sutures

These materials resist enzymatic digestion or hydrolysis. They become encapsulated by fibrous tissue and remain permanently (unless removed). They are used in tissues requiring long-term support or for exterior skin closure where they will be removed later.

**Table 2: Non-Absorbable Suture Materials**

| Suture Material | Type | Structure | Color | Common Clinical Uses | Key Features |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Silk** | Natural | **Braided** | Black | Securing **surgical drains**, Ligation of vessels, Mucosa | Made from silkworm larvae. Excellent handling and knot security. High capillarity (wicks bacteria) and tissue reaction. |
| **Nylon** (Ethilon) | Synthetic | **Monofilament** | Black/ Green | **Skin closure** (interrupted), Tendon repair, Nerve repair | High tensile strength, low tissue reactivity. Knot security is lower than silk (memory). |
| **Polypropylene** (Prolene) | Synthetic | **Monofilament** | Blue | **Vascular anastomosis**, Hernia mesh fixation, Abdominal closure | Very high tensile strength. Minimal tissue reaction. High **memory** (returns to original shape), requires multiple throws for knot security. |
| **Polyester** (Ethibond) | Synthetic | **Braided** | Green/ White | Tendon repair, Valve replacement | High tensile strength. Coated to improve handling. |
| **Stainless Steel** | Synthetic | Monofilament or Twisted | Silver | **Sternotomy** closure (post-CABG), Orthopaedics | Highest tensile strength. Can be difficult to handle. No tissue reaction. |

---

### Clinical Pearls and Rules

*   **Jenkin's Rule:** When closing the rectus sheath or abdomen with a continuous suture, the length of the suture thread used should be at least **4 times** the length of the wound to prevent incisional hernia (Suture length : Wound length = 4:1).
*   **Suture Sizing:** Suture diameter is measured in tenths of a millimeter. The more "zeros" in the number, the thinner the suture.
    *   **10-0**: Microvascular/Ophthalmic surgery (Thinnest)
    *   **6-0**: Face/Cosmetic areas (e.g., Blepharoplasty)
    *   **3-0**: Bowel anastomosis
    *   **1**: Rectus sheath closure (Thick).
*   **Infection Risk:** Multifilament sutures (Silk, Vicryl) have capillary action and interstices where bacteria can lodge. They should be avoided in heavily contaminated wounds. Monofilament sutures (Prolene, Nylon, PDS) are preferred in the presence of infection.

### Mnemonic for Suture Degradation

**"Natural Enzymes, Synthetic Water"**
*   **Natural** sutures (Catgut, Silk) are degraded by **Enzymatic** reaction (Proteolysis) – *High inflammation.*
*   **Synthetic** sutures (Vicryl, PDS) are degraded by **Water** (Hydrolysis) – *Low inflammation.*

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
