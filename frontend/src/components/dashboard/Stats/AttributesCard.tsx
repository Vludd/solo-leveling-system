import { AttributeButton } from "@/components/Attribute";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import type { Attribute } from "@/types/Attribute";

import { 
  ChevronRight, 
  GripVertical, 
} from "lucide-react";
import { useNavigate } from "react-router-dom";

interface Props {
  attributes: Attribute[]
}

export default function AttributesCard({attributes}: Props) {
  const navigate = useNavigate();
  
  return (
    <Card className="min-w-100">
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          <p>Attributes</p>
          <GripVertical className="w-4 h-4 cursor-move"/>
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="flex flex-col items-left gap-2">
          {attributes.map((attribute) => (
            <AttributeButton key={attribute.id} attribute={attribute} toDetails={() => navigate(`/attribute/${attribute.id}`)}/>
          ))}
        </div>
      </CardContent>
      <CardFooter className="flex justify-end">
        <Button
          variant="ghost"
          className="cursor-pointer"
          onClick={() => navigate("/attributes")}
        >
          View All<ChevronRight />
        </Button>
      </CardFooter>
    </Card>
  )
}
