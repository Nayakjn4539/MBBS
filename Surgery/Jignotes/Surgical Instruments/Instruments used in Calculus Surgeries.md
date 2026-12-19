---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 488
---

# Instruments Used in Calculus Surgeries

The management of calculi (stones) in the [[Bilirubin Metabolism|Gallbladder]], Common Bile Duct, [[Kidney]], and [[Urinary Bladder]] involves a specific set of instruments designed to grasp, crush, or extract stones without damaging the delicate surrounding mucosa.

### 1. Instruments for Biliary Calculi (Open Surgery)

These instruments are primarily used during Open Cholecystectomy and Choledocholithotomy (opening the Common Bile Duct).

#### **Desjardin's Choledocholithotomy Forceps**
This is the hallmark instrument for removing stones from the bile duct.

*   **Structure:**
    *   It is a long instrument with a screw joint.
    *   **No Ratchet:** There is no catch or ratchet on the handles. This prevents accidental crushing of the stone (which would leave debris) or crushing of the mucosal wall.
    *   **Fenestrated Blades:** The tips are spoon-shaped and fenestrated (have a window). This design allows the stone to be gripped firmly while allowing bile to escape, preventing a suction effect that might trap the mucosa.
    *   **Curvature:** The shaft is curved to facilitate entry into the Common Bile Duct (CBD).
*   **Uses:**
    *   Extraction of stones from the CBD during Choledocholithotomy.
    *   Removal of gallstones from the Gallbladder (less common).
*   **Mechanism:** The instrument is introduced closed, opened inside the duct to grasp the stone, and withdrawn gently.

> [!warning] Diagram Alert
> Drawing of Desjardin's forceps focusing on the fenestrated tip and lack of ratchet

#### **Bakes' Biliary Dilators**
*   **Structure:**
    *   Long, malleable metal shaft.
    *   **Olive-shaped tip:** The tip is solid and olive-shaped, available in graded sizes (e.g., 3mm to 10mm).
    *   The shaft can be bent to suit the angle of the duct.
*   **Uses:**
    *   To dilate the Ampulla of Vater during CBD exploration.
    *   To test the patency of the ampulla (confirming free flow into the Duodenum).
    *   To detect distal strictures or impacted stones.

#### **Moynihan's Cholecystectomy Forceps**
*   **Structure:**
    *   Curved haemostatic forceps with transverse serrations.
    *   More robust and has a shorter, more curved jaw compared to standard artery forceps.
*   **Uses:**
    *   Used to clamp the Cystic Pedicle (cystic duct and cystic artery) during cholecystectomy.
    *   Also used to hold the fundus of the gallbladder (though traumatic).

#### **Kehr's T-Tube**
*   **Structure:**
    *   Made of latex or silicone.
    *   Shaped like the letter 'T'.
*   **Uses:**
    *   Placed into the Common Bile Duct after exploration (Choledochotomy) to drain bile externally.
    *   Prevents bile leakage (biliary peritonitis) and stricture formation due to post-operative oedema.
    *   Allows for post-operative T-tube Cholangiogram (dye study) to check for residual stones.

---

### 2. Instruments for Renal Calculi (Open Surgery)

Used during Open Pyelolithotomy (stone removal from renal pelvis) or Nephrolithotomy.

#### **Randall's Kidney Stone Forceps**
*   **Structure:**
    *   Similar to Desjardin's but lighter.
    *   **No Ratchet:** To avoid crushing the stone.
    *   **Fenestrated Tips:** To grasp stones securely.
    *   **Variations:** Available with different degrees of curvature (Quarter curve, Half curve, Full curve) to reach different Renal Calyces.
*   **Uses:**
    *   Removal of stones from the renal pelvis and calyces during open surgery.

| Feature | **Desjardin's Forceps** | **Randall's Forceps** |
| :--- | :--- | :--- |
| **Primary Site** | Common Bile Duct (CBD) | Renal Pelvis / Calyces |
| **Curvature** | Standard curve | Multiple curvatures available |
| **Build** | Heavier/Stouter | Lighter/Finer |

> [!warning] Diagram Alert
> Comparison drawing of Desjardin's vs Randall's forceps

---

### 3. Instruments for Bladder and Ureteric Calculi

#### **Dormia Basket**
*   **Structure:**
    *   Consists of a wire basket (usually helical) that expands when pushed out of its sheath.
    *   Passed endoscopically.
*   **Uses:**
    *   Retrieval of stones from the [[Ureter]] during Ureteroscopy.
    *   Retrieval of stone fragments after lithotripsy.
*   **Mechanism:** The basket is passed past the stone in a closed state, opened proximal to the stone, and gently withdrawn to entrap the calculus.

#### **Lithotrite**
*   **Structure:**
    *   A heavy, crushing instrument with powerful jaws.
    *   Passed through the urethra into the bladder.
*   **Uses:**
    *   **Litholapaxy:** Crushing large Bladder Stones into smaller fragments which are then washed out.
*   **Note:** Largely replaced by laser or pneumatic lithotripsy in modern practice but historically significant.

---

### 4. General Surgical Instruments Used in Stone Surgery

While not exclusive to stone surgery, these are essential for access and exposure.

#### **Rampley's Sponge Holder**
*   **Structure:** Long instrument with fenestrated, serrated oval tips and a ratchet.
*   **Uses in Stone Surgery:**
    *   To hold gauze pieces for "painting" (cleaning) the abdomen with antiseptic solution (e.g., Povidone Iodine).
    *   To hold the gallbladder fundus (sometimes) if retrieval bags are not used.

#### **Towel Clips (Doyen's / Mayo's)**
*   **Structure:** Cross-action (Doyen) or curved tips (Mayo) with sharp points.
*   **Uses:**
    *   To fix the draping towels to the skin to isolate the sterile field.
    *   To fix the suction tube or cautery wire to the drapes.

#### **Langenbeck's Retractor**
*   **Structure:** L-shaped manual retractor.
*   **Uses:**
    *   Retracting soft tissues and abdominal wall layers to expose the Gallbladder or Kidney.

#### **Deaver's Retractor**
*   **Structure:** "Question mark" shaped (?) manual retractor.
*   **Uses:**
    *   Deep retraction of viscera (e.g., Liver, Stomach) during open cholecystectomy or renal surgery.

---

### Mnemonics for Identification

*   **Desjardin's vs. Randall's:** "Desjardin's does the **D**uct (CBD), **R**andall's does the **R**enal."
*   **T-Tube:** "T for **T**emporary drainage of the **T**ree (Biliary Tree)."

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
