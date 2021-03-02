(import [fenics :as *]
        [pandas :as pd])

(defn tup-df [index-l cols-l]
  (setv tup-table (lfor j index-l
                        (lfor i cols-l
                              (, i j)))
        index 
        ((. pd
            MultiIndex from_product ) 
          [["ind_name"] index-l]
         :names ["" ""])

        columns 
        ((. pd
            MultiIndex from_product ) 
          [["col_name"] cols-l]
         :names ["" ""]))

  (.DataFrame pd tup-table
              :index index
              :columns columns)
  )


(setv rev_l (lfor i (range 4 0 -1) (* 8 (** 2 i)))
      rev_l3 (lfor i (range 4 1 -1) (* i 30)))

(setv df (tup-df rev_l3 rev_l))

(defn vall-s [x] (+ (get x 0)
                    (get x 1)))

(.applymap df vall-s)
