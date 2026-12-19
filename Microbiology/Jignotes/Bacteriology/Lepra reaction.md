---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 142
---

# Lepra reaction

### **Lepra Reactions**

[[Leprosy\|Lepra reactions]] are acute inflammatory episodes that interrupt the relatively stable, chronic course of leprosy caused by [[Mycobacterium leprae]]. These immune-mediated complications can cause severe nerve and tissue damage if not promptly managed.

> [!warning] Diagram Alert
> flowchart showing the immunological pathways and clinical differences between type 1 and type 2 lepra reactions

### **Classification of Lepra Reactions**

#### **1. Type 1 Lepra Reaction (Reversal Reaction)**
*   **Immunological Basis:** It is a cell-mediated, Type 4 hypersensitivity reaction.
*   **Clinical Presentation:** Characterized by the acute **inflammation of existing lesions**. The previously stable, hypopigmented or erythematous skin plaques suddenly become swollen, red, and tender.
*   **Target Tissues:** Often involves rapid swelling of peripheral nerves, which can lead to irreversible nerve damage and loss of function if left untreated.

#### **2. Type 2 Lepra Reaction (Erythema Nodosum Leprosum)**
*   **Immunological Basis:** It is an immune complex-mediated, Type 3 hypersensitivity reaction. It primarily occurs in multibacillary forms (such as lepromatous leprosy) where the humoral immune response is highly exaggerated.
*   **Clinical Presentation:** Characterized by the sudden appearance of new, **painful red nodules** known as [[Leprosy|erythema nodosum leprosum]].
*   **Systemic Features:** Often associated with systemic symptoms such as fever, joint pain, and inflammation of other organs (e.g., iridocyclitis, orchitis).

#### **3. Lucio Phenomenon**
*   **Epidemiology:** An unusual and severe reaction primarily seen in patients from Mexico and the Caribbean.
*   **Clinical Presentation:** Presents as a **diffuse dermal infiltration** without clearly defined visible skin lesions, a condition termed diffuse lepromatosis. It can progress to necrotizing vasculitis and widespread ulceration.

### **Comparison of Type 1 and Type 2 Lepra Reactions**

| Feature | Type 1 Lepra Reaction | Type 2 Lepra Reaction (ENL) |
| :--- | :--- | :--- |
| **Immune Mechanism** | Type 4 hypersensitivity (Cell-mediated) | Type 3 hypersensitivity (Immune complex) |
| **Skin Manifestations** | Inflammation and swelling of **existing lesions** | Appearance of new, **painful red nodules** |
| **Systemic Symptoms** | Usually absent or mild | Prominent (fever, malaise, internal organ involvement) |

> **Mnemonic for Lepra Reactions:**
> **"14-23 Rule"**
> Type **1** reaction = Type **4** hypersensitivity
> Type **2** reaction = Type **3** hypersensitivity

### **Management and Treatment**

The primary goal of treating Lepra reactions is to suppress the acute immune response and prevent permanent nerve damage while continuing to eradicate the bacilli.

*   **Continuation of Antimicrobial Therapy:** It is crucial to **continue anti-leprosy treatment** (ALT/MDT). Do *not* stop the primary antibacterial drugs.
*   **Anti-inflammatory Agents:** 
    *   **Corticosteroids:** Promptly start systemic steroids to suppress the severe inflammation and alleviate nerve swelling in both Type 1 and Type 2 reactions.
    *   **[[Thalidomide]]:** Specifically indicated and highly effective for the management of severe erythema nodosum leprosum (Type 2 reaction).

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
